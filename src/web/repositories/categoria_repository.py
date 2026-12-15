"""
CategoriaRepository (Data Access) - Mochila Cheia

Consulta as categorias de materiais escolares. Usado principalmente para
traduzir o nome escolhido no formulário de publicação no id correspondente
da tabela CATEGORIA.

Responsável: Júlio (Backend e Análise de Fluxo)
"""

from typing import Optional

from src.web.repositories.base_repository import BaseRepository


class CategoriaRepository(BaseRepository):
    """Operações de leitura para a tabela CATEGORIA."""

    tabela = "CATEGORIA"
    chave = "id_categoria"

    def listar_ativas(self) -> list:
        """Categorias ativas, em ordem alfabética."""
        sql = "SELECT * FROM CATEGORIA WHERE ativa = 1 ORDER BY nome"
        return self._conn().execute(sql).fetchall()

    def id_por_nome(self, nome: str) -> int:
        """
        Resolve o id da categoria a partir do nome vindo do formulário.

        Tenta correspondência exata e, em seguida, aproximada (LIKE) — assim
        o valor "Escrita" do formulário casa com "Material de Escrita" do
        seed. Recai em 'Outros' quando nada corresponde.
        """
        conn = self._conn()
        linha = conn.execute(
            "SELECT id_categoria FROM CATEGORIA WHERE nome = ?", (nome,)
        ).fetchone()
        if linha is None:
            linha = conn.execute(
                "SELECT id_categoria FROM CATEGORIA WHERE nome LIKE ?", (f"%{nome}%",)
            ).fetchone()
        if linha is None:
            linha = conn.execute(
                "SELECT id_categoria FROM CATEGORIA WHERE nome = 'Outros'"
            ).fetchone()
        return linha["id_categoria"] if linha else 1

    def id_exato(self, nome: str) -> Optional[int]:
        """
        Id de uma categoria ativa pelo nome exato, ou None. A API usa esta
        busca estrita (e não id_por_nome, que recai em 'Outros') para poder
        responder 422 quando o cliente manda uma categoria inexistente.
        """
        linha = self._conn().execute(
            "SELECT id_categoria FROM CATEGORIA WHERE nome = ? AND ativa = 1", (nome,)
        ).fetchone()
        return linha["id_categoria"] if linha else None
