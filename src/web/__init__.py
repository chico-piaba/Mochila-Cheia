"""
Mochila Cheia - MVP Web (Flask)
===============================

Application Factory: ponto único de criação e configuração da aplicação web.
Concentra a inicialização das camadas e o registro dos módulos (blueprints),
mantendo o app desacoplado e testável.

Arquitetura (MVC em camadas):

    Apresentação (Jinja/templates + static)
            │
    Controle  (blueprints/*  — rotas Flask)
            │
    Domínio   (src/models/*  — classes POO: regras de negócio)
            │
    Persistência (database.py + repositories/* — SQLite)

Responsável: Rodrigo (Gestão, Comunicação e Arquitetura)
"""

import json
from pathlib import Path

from flask import Flask
from flasgger import Swagger

from src.web.config import config_por_nome


def create_app(ambiente: str = "default") -> Flask:
    """
    Cria e configura a instância da aplicação Flask.

    Args:
        ambiente: chave de configuração ("development", "production", "default").

    Returns:
        Aplicação Flask pronta para rodar.
    """

    app = Flask(__name__)
    app.config.from_object(config_por_nome.get(ambiente, config_por_nome["default"]))
    app.json.ensure_ascii = False  # JSON da API com acentos legíveis ("ótimo", não "\u00f3timo")

    # Contrato OpenAPI servido em /apidocs. Caminho relativo à raiz do projeto
    # (e não ao diretório atual), para o app subir de qualquer pasta.
    spec_path = Path(__file__).resolve().parents[2] / "docs" / "api" / "apispec_1.json"
    with open(spec_path, "r", encoding="utf-8") as file:
        swagger_template = json.load(file)
    Swagger(app, template=swagger_template)

    # Camada de persistência (conexão por requisição + comando init-db)
    from src.web import database
    database.init_app(app)

    # Camada de controle (registro dos módulos/blueprints)
    from src.web.blueprints import registrar_blueprints
    registrar_blueprints(app)

    return app
