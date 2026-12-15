"""
Testes da Aplicação Web - Mochila Cheia

Sobem a aplicação real (app factory) contra um banco SQLite temporário,
criado do zero a partir de schema.sql + seed.sql, e fazem requisições com o
test client do Flask. São estes testes que a esteira de CI roda antes de
deixar o Docker construir a imagem.

Execute com: pytest tests/test_web.py -v
"""

import pytest

from src.web import create_app
from src.web.database import init_db


@pytest.fixture
def app(tmp_path, monkeypatch):
    """Aplicação com banco isolado em pasta temporária (não toca no banco real)."""
    monkeypatch.setenv("MOCHILA_DB", str(tmp_path / "teste.db"))
    app = create_app("production")
    app.config.update(TESTING=True, DATABASE_PATH=str(tmp_path / "teste.db"))
    with app.app_context():
        init_db()
    return app


@pytest.fixture
def client(app):
    return app.test_client()


class TestApi:
    """Rotas JSON (equivalentes à /api/soma do roteiro)."""

    def test_saude_responde_ok(self, client):
        resposta = client.get("/api/saude")
        assert resposta.status_code == 200
        assert resposta.get_json() == {"status": "ok", "servico": "mochila-cheia"}

    def test_resumo_traz_todos_os_campos(self, client):
        dados = client.get("/api/resumo").get_json()
        assert set(dados) == {
            "total_doadores", "total_receptores", "itens_disponiveis",
            "itens_doados", "doacoes_concluidas", "pontos_ativos",
        }

    def test_resumo_le_o_seed(self, client):
        dados = client.get("/api/resumo").get_json()
        assert dados["itens_disponiveis"] > 0
        assert dados["pontos_ativos"] > 0


class TestPaginas:
    """As telas principais renderizam com o banco recém-criado."""

    @pytest.mark.parametrize("url", ["/", "/splash", "/itens/", "/pontos/", "/auth/login"])
    def test_pagina_publica_abre(self, client, url):
        assert client.get(url).status_code == 200

    def test_ponto_inexistente_da_404(self, client):
        assert client.get("/pontos/999999").status_code == 404


# ----------------------------------------------------------------------
# API RESTful (EP2 - Projeto Integrado): sessão + CRUD de itens
# ----------------------------------------------------------------------

DOADORA = {"email": "maria.silva@email.com", "senha": "senha123"}
OUTRO_DOADOR = {"email": "carlos.lima@email.com", "senha": "senha123"}
MODERADOR = {"email": "admin@mochilacheia.com", "senha": "senha123"}

NOVO_ITEM = {
    "titulo": "Estojo Duplo Vermelho",
    "descricao": "Estojo com dois zíperes, sem rasgos.",
    "categoria": "Estojos",
    "estado_conservacao": "pouco_usado",
}


def entrar(client, credenciais):
    resposta = client.post("/api/sessao", json=credenciais)
    assert resposta.status_code == 200, resposta.get_json()
    return resposta.get_json()


def publicar(client, **mudancas):
    resposta = client.post("/api/itens", json={**NOVO_ITEM, **mudancas})
    assert resposta.status_code == 201, resposta.get_json()
    return resposta


def id_com_status(client, status):
    """Id de um item do seed com o status pedido (lido pela própria API)."""
    return client.get(f"/api/itens?status={status}").get_json()[0]["id"]


class TestApiSessao:

    def test_login_devolve_usuario(self, client):
        dados = entrar(client, DOADORA)
        assert dados["tipo"] == "doador"
        assert "senha_hash" not in dados

    def test_senha_errada_da_401(self, client):
        resposta = client.post("/api/sessao", json={**DOADORA, "senha": "errada"})
        assert resposta.status_code == 401
        assert "erro" in resposta.get_json()

    def test_corpo_vazio_da_400(self, client):
        assert client.post("/api/sessao", json={}).status_code == 400

    def test_logout_encerra_a_sessao(self, client):
        entrar(client, DOADORA)
        assert client.delete("/api/sessao").status_code == 204
        assert client.post("/api/itens", json=NOVO_ITEM).status_code == 401


class TestApiItensLeitura:

    def test_categorias_lista_o_seed(self, client):
        nomes = {c["nome"] for c in client.get("/api/categorias").get_json()}
        assert {"Mochilas", "Livros", "Estojos"} <= nomes

    def test_lista_so_traz_disponiveis(self, client):
        itens = client.get("/api/itens").get_json()
        assert itens and all(i["status"] == "disponivel" for i in itens)

    def test_filtro_por_categoria(self, client):
        itens = client.get("/api/itens?categoria=Mochilas").get_json()
        assert itens and all(i["categoria"] == "Mochilas" for i in itens)

    def test_status_privado_na_listagem_da_400(self, client):
        assert client.get("/api/itens?status=pendente_moderacao").status_code == 400

    def test_obter_item(self, client):
        id_item = id_com_status(client, "disponivel")
        dados = client.get(f"/api/itens/{id_item}").get_json()
        assert dados["id"] == id_item
        assert set(dados["doador"]) == {"id", "nome"}

    def test_item_inexistente_da_404_em_json(self, client):
        resposta = client.get("/api/itens/999999")
        assert resposta.status_code == 404
        assert resposta.is_json

    def test_rota_desconhecida_na_api_responde_json(self, client):
        resposta = client.get("/api/nao-existe")
        assert resposta.status_code == 404 and resposta.is_json

    def test_metodo_nao_suportado_da_405(self, client):
        resposta = client.patch("/api/itens/1", json={})
        assert resposta.status_code == 405 and resposta.is_json
        assert "PUT" in resposta.headers["Allow"]


class TestApiItensEscrita:

    def test_ciclo_completo_post_get_put_delete(self, client):
        entrar(client, DOADORA)

        criado = publicar(client)
        dados = criado.get_json()
        assert dados["status"] == "pendente_moderacao"
        assert criado.headers["Location"].endswith(f"/api/itens/{dados['id']}")

        url = f"/api/itens/{dados['id']}"
        assert client.get(url).status_code == 200  # o dono vê o próprio pendente

        alterado = client.put(url, json={**NOVO_ITEM, "titulo": "Estojo Duplo Azul",
                                         "estado_conservacao": "usado"})
        assert alterado.status_code == 200
        assert alterado.get_json()["titulo"] == "Estojo Duplo Azul"
        assert alterado.get_json()["estado_conservacao"] == "usado"

        assert client.delete(url).status_code == 204
        assert client.get(url).status_code == 404

    def test_publicar_sem_login_da_401(self, client):
        assert client.post("/api/itens", json=NOVO_ITEM).status_code == 401

    def test_publicar_sem_json_da_400(self, client):
        entrar(client, DOADORA)
        assert client.post("/api/itens", data="x").status_code == 400

    @pytest.mark.parametrize("mudanca", [
        {"titulo": ""},
        {"titulo": "ab"},
        {"categoria": "Categoria que não existe"},
        {"estado_conservacao": "quebrado"},
    ])
    def test_publicar_invalido_da_422(self, client, mudanca):
        entrar(client, DOADORA)
        resposta = client.post("/api/itens", json={**NOVO_ITEM, **mudanca})
        assert resposta.status_code == 422
        assert "erro" in resposta.get_json()

    def test_pendente_e_invisivel_para_outros(self, client):
        entrar(client, DOADORA)
        url = publicar(client).headers["Location"]
        client.delete("/api/sessao")
        assert client.get(url).status_code == 404  # anônimo
        entrar(client, MODERADOR)
        assert client.get(url).status_code == 200  # moderador vê a fila

    def test_editar_item_de_outro_da_403(self, client):
        entrar(client, DOADORA)
        id_item = id_com_status(client, "disponivel")
        dono = client.get(f"/api/itens/{id_item}").get_json()["doador"]["id"]
        client.delete("/api/sessao")
        entrar(client, OUTRO_DOADOR if dono == 1 else DOADORA)
        assert client.put(f"/api/itens/{id_item}", json=NOVO_ITEM).status_code == 403
        assert client.delete(f"/api/itens/{id_item}").status_code == 403

    def test_moderador_pode_excluir(self, client):
        entrar(client, DOADORA)
        url = publicar(client).headers["Location"]
        client.delete("/api/sessao")
        entrar(client, MODERADOR)
        assert client.delete(url).status_code == 204

    @pytest.mark.parametrize("status", ["reservado", "doado"])
    def test_item_comprometido_nao_muda_409(self, client, status):
        entrar(client, MODERADOR)
        id_item = id_com_status(client, status)
        assert client.delete(f"/api/itens/{id_item}").status_code == 409
