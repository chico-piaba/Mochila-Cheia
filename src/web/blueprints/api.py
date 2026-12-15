"""
Módulo de API RESTful (Controller JSON) - Mochila Cheia

Rotas que recebem e devolvem JSON, para clientes que não são o navegador:
a esteira de CI/CD, painéis externos, aplicativos móveis, bots.

    Monitoramento
        GET    /api/saude              -> o contêiner está de pé? (health check)
        GET    /api/resumo             -> números gerais do sistema

    Sessão (login por JSON; o cookie de sessão vale para as rotas protegidas)
        POST   /api/sessao             -> autentica (e-mail + senha)
        DELETE /api/sessao             -> encerra a sessão

    Recursos
        GET    /api/categorias         -> categorias aceitas ao publicar
        GET    /api/itens              -> lista itens (filtros: status, categoria)
        GET    /api/itens/<id>         -> um item
        POST   /api/itens              -> publica um item          (login)
        PUT    /api/itens/<id>         -> substitui os dados do item (dono)
        DELETE /api/itens/<id>         -> remove o item             (dono/moderador)

Convenções:
    - Corpo e resposta em application/json; erros sempre como
      {"erro": "<mensagem>"} com o status HTTP correspondente.
    - 201 + cabeçalho Location na criação; 204 sem corpo na exclusão.
    - Itens ainda não aprovados (pendente_moderacao/recusado) só são visíveis
      para o dono e para o moderador — a moderação continua valendo na API.

Responsável: Rodrigo (Arquitetura / DevOps)
"""

from flask import Blueprint, jsonify, request, url_for, session

from src.web.repositories import (
    CategoriaRepository, EstatisticasRepository, ItemRepository, UsuarioRepository,
)
from src.web.repositories.item_repository import ESTADO_BD_PARA_ROTULO
from src.web.sessao import iniciar_sessao, usuario_logado

api_bp = Blueprint("api", __name__)

# Status que qualquer pessoa pode consultar; os demais são privados.
STATUS_PUBLICOS = {"disponivel", "reservado", "doado"}
# Status em que o item já está comprometido com um receptor.
STATUS_TRAVADOS = {"reservado", "doado"}


# ----------------------------------------------------------------------
# Auxiliares
# ----------------------------------------------------------------------

def erro(status: int, mensagem: str):
    """Resposta de erro padronizada da API."""
    return jsonify(erro=mensagem), status


def item_para_json(linha) -> dict:
    """Representação pública de um item (sem colunas internas do banco)."""
    return {
        "id": linha["id_item"],
        "titulo": linha["titulo"],
        "descricao": linha["descricao"],
        "categoria": linha["categoria"],
        "estado_conservacao": linha["estado_conservacao"],
        "estado_rotulo": ESTADO_BD_PARA_ROTULO.get(linha["estado_conservacao"]),
        "status": linha["status"],
        "localizacao": linha["localizacao"],
        "foto_url": linha["foto_url"],
        "doador": {"id": linha["doador_id"], "nome": linha["doador_nome"]},
    }


def pode_ver(item: dict, usuario) -> bool:
    """Itens fora do catálogo só aparecem para o dono e para o moderador."""
    if item["status"] in STATUS_PUBLICOS:
        return True
    if usuario is None:
        return False
    return usuario["id"] == item["doador_id"] or usuario["tipo"] == "moderador"


def validar_item(dados) -> tuple:
    """
    Valida o corpo de POST/PUT /api/itens.

    Returns:
        (campos_validos, None) ou (None, resposta_de_erro)
    """
    if not isinstance(dados, dict):
        return None, erro(400, "Envie um corpo JSON (Content-Type: application/json).")

    titulo = str(dados.get("titulo") or "").strip()
    descricao = str(dados.get("descricao") or "").strip()
    categoria = str(dados.get("categoria") or "").strip()
    estado = str(dados.get("estado_conservacao") or "").strip()

    faltando = [nome for nome, valor in
                (("titulo", titulo), ("categoria", categoria), ("estado_conservacao", estado))
                if not valor]
    if faltando:
        return None, erro(422, f"Campos obrigatórios ausentes: {', '.join(faltando)}.")
    if len(titulo) < 3 or len(titulo) > 100:
        return None, erro(422, "O título deve ter entre 3 e 100 caracteres.")
    if estado not in ESTADO_BD_PARA_ROTULO:
        validos = ", ".join(ESTADO_BD_PARA_ROTULO)
        return None, erro(422, f"estado_conservacao inválido. Use um de: {validos}.")

    categoria_id = CategoriaRepository().id_exato(categoria)
    if categoria_id is None:
        return None, erro(422, "Categoria inexistente. Consulte GET /api/categorias.")

    return {
        "titulo": titulo,
        "descricao": descricao,
        "categoria_id": categoria_id,
        "estado_conservacao": estado,
    }, None


@api_bp.app_errorhandler(404)
@api_bp.app_errorhandler(405)
def erro_http_json(e):
    """
    Sob /api/*, URL inexistente (404) e método não suportado (405) também
    respondem em JSON; no resto do site mantém a página HTML padrão.
    """
    if request.path.startswith("/api/"):
        resposta, status = erro(e.code, e.description)
        if e.code == 405 and e.valid_methods:
            resposta.headers["Allow"] = ", ".join(e.valid_methods)
        return resposta, status
    return e


# ----------------------------------------------------------------------
# Monitoramento
# ----------------------------------------------------------------------

@api_bp.route("/saude", methods=["GET"])
def saude():
    """Health check: responde sem tocar no banco."""
    return jsonify(status="ok", servico="mochila-cheia")


@api_bp.route("/resumo", methods=["GET"])
def resumo():
    """Números gerais (doadores, receptores, itens, doações, pontos)."""
    return jsonify(EstatisticasRepository().resumo())


# ----------------------------------------------------------------------
# Sessão
# ----------------------------------------------------------------------

@api_bp.route("/sessao", methods=["POST"])
def criar_sessao():
    """Login por JSON: abre a mesma sessão (cookie) usada pelo site."""
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict) or not dados.get("email") or not dados.get("senha"):
        return erro(400, "Informe 'email' e 'senha' no corpo JSON.")

    usuario = UsuarioRepository().autenticar(dados["email"], dados["senha"])
    if usuario is None:
        return erro(401, "E-mail ou senha incorretos.")

    iniciar_sessao(usuario)
    return jsonify(
        id=usuario["id_usuario"], nome=usuario["nome"], tipo=usuario["tipo_usuario"]
    ), 200


@api_bp.route("/sessao", methods=["DELETE"])
def encerrar_sessao():
    """Logout: apaga a sessão. Idempotente — 204 mesmo sem sessão aberta."""
    session.clear()
    return "", 204


# ----------------------------------------------------------------------
# Categorias
# ----------------------------------------------------------------------

@api_bp.route("/categorias", methods=["GET"])
def listar_categorias():
    """Categorias ativas: os valores aceitos no campo 'categoria' dos itens."""
    linhas = CategoriaRepository().listar_ativas()
    return jsonify([
        {"id": c["id_categoria"], "nome": c["nome"], "descricao": c["descricao"]}
        for c in linhas
    ])


# ----------------------------------------------------------------------
# Itens (CRUD)
# ----------------------------------------------------------------------

@api_bp.route("/itens", methods=["GET"])
def listar_itens():
    """Lista itens do catálogo. Filtros: ?status=disponivel|reservado|doado&categoria=Livros"""
    status = request.args.get("status", "disponivel")
    if status not in STATUS_PUBLICOS:
        validos = ", ".join(sorted(STATUS_PUBLICOS))
        return erro(400, f"status inválido para listagem pública. Use um de: {validos}.")

    linhas = ItemRepository().listar_por_status(status, request.args.get("categoria"))
    return jsonify([item_para_json(linha) for linha in linhas])


@api_bp.route("/itens/<int:id_item>", methods=["GET"])
def obter_item(id_item):
    """Um item pelo id. 404 se não existir ou se ainda não for público."""
    item = ItemRepository().buscar_detalhe(id_item)
    if item is None or not pode_ver(item, usuario_logado()):
        return erro(404, "Item não encontrado.")
    return jsonify(item_para_json(item))


@api_bp.route("/itens", methods=["POST"])
def criar_item():
    """Publica um item em nome do usuário logado. Nasce pendente de moderação."""
    usuario = usuario_logado()
    if usuario is None:
        return erro(401, "Autentique-se em POST /api/sessao antes de publicar.")

    campos, resposta_erro = validar_item(request.get_json(silent=True))
    if resposta_erro:
        return resposta_erro

    repo = ItemRepository()
    id_item = repo.criar(doador_id=usuario["id"], **campos)
    item = item_para_json(repo.buscar_detalhe(id_item))

    resposta = jsonify(item)
    resposta.status_code = 201
    resposta.headers["Location"] = url_for("api.obter_item", id_item=id_item)
    return resposta


@api_bp.route("/itens/<int:id_item>", methods=["PUT"])
def atualizar_item(id_item):
    """Substitui título, descrição, categoria e estado de um item do próprio doador."""
    usuario = usuario_logado()
    if usuario is None:
        return erro(401, "Autentique-se em POST /api/sessao antes de editar.")

    repo = ItemRepository()
    item = repo.buscar_detalhe(id_item)
    if item is None or not pode_ver(item, usuario):
        return erro(404, "Item não encontrado.")
    if item["doador_id"] != usuario["id"]:
        return erro(403, "Só o doador que publicou o item pode editá-lo.")
    if item["status"] in STATUS_TRAVADOS:
        return erro(409, f"Item {item['status']}: não pode mais ser editado.")

    campos, resposta_erro = validar_item(request.get_json(silent=True))
    if resposta_erro:
        return resposta_erro

    repo.atualizar(id_item=id_item, **campos)
    return jsonify(item_para_json(repo.buscar_detalhe(id_item)))


@api_bp.route("/itens/<int:id_item>", methods=["DELETE"])
def excluir_item(id_item):
    """Remove um item (dono ou moderador), desde que não esteja reservado/doado."""
    usuario = usuario_logado()
    if usuario is None:
        return erro(401, "Autentique-se em POST /api/sessao antes de excluir.")

    repo = ItemRepository()
    item = repo.buscar_detalhe(id_item)
    if item is None or not pode_ver(item, usuario):
        return erro(404, "Item não encontrado.")
    if item["doador_id"] != usuario["id"] and usuario["tipo"] != "moderador":
        return erro(403, "Só o doador do item ou um moderador pode excluí-lo.")
    if item["status"] in STATUS_TRAVADOS:
        return erro(409, f"Item {item['status']}: há uma doação em andamento ligada a ele.")

    repo.excluir(id_item)
    return "", 204
