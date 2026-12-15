# 🎒 Projeto Mochila Cheia

[![Esteira de CI/CD](https://github.com/chico-piaba/Mochila-Cheia/actions/workflows/ci-pipeline.yml/badge.svg)](https://github.com/chico-piaba/Mochila-Cheia/actions/workflows/ci-pipeline.yml)

O **Mochila Cheia** é uma plataforma digital (aplicativo web) que visa conectar doadores de materiais escolares a estudantes que necessitam desses itens. A solução busca combater o desperdício, promover a sustentabilidade e gerar impacto social positivo, facilitando o acesso a recursos educacionais para famílias de baixa renda.

> **Projeto Integrado III** - Análise e Desenvolvimento de Sistemas (ADS)  
> Universidade Federal do Cariri (UFCA) - Centro de Educação a Distância (CEAD)

---

## 📋 Índice

- [Objetivo](#-objetivo)
- [Importância da Experiência do Usuário (UX)](#-importância-da-experiência-do-usuário-ux)
- [Contextualização do Projeto](#-contextualização-do-projeto)
- [Funcionalidades Principais](#-funcionalidades-principais-mvp)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Como Executar](#-como-executar)
- [Integração Contínua (CI/CD)](#-integração-contínua-cicd)
- [Arquitetura, Documentação e Cobertura da API](#-arquitetura-documentação-e-cobertura-da-api)
- [Possíveis Usos da Nossa API](#-possíveis-usos-da-nossa-api)
- [Demonstração do MVP](#-demonstração-do-mvp)
- [Processo de Desenvolvimento](#-processo-de-desenvolvimento)
- [Como Utilizar a Aplicação](#-componente-extensionista-como-utilizar-a-aplicação)
- [Classes do Sistema](#-classes-do-sistema)
- [Banco de Dados](#-banco-de-dados)
- [Wireframe e Sitemap](#-wireframe-e-sitemap-do-mvp)
- [Possíveis Usos da Nossa Solução](#-componente-extensionista-possíveis-usos-da-nossa-solução)
- [O que é Projeto Físico de Banco de Dados](#-componente-extensionista-o-que-é-projeto-físico-de-banco-de-dados)
- [Como Prototipar um Wireframe](#-componente-extensionista-como-prototipar-um-wireframe)
- [O que é Arquitetura de Software](#-componente-extensionista-o-que-é-arquitetura-de-software)
- [Equipe](#-equipe)
- [Licença](#-licença)

---

## 🎯 Objetivo

Criar uma ponte eficiente e confiável entre quem tem materiais para doar e quem precisa, oferecendo um processo com logística simples, seguro e que garanta a privacidade dos usuários.

### O Problema

- **85% das famílias** têm o orçamento impactado pelos gastos com material escolar
- Em favelas, esse número chega a **89%** das famílias
- A falta de recursos básicos contribui para a **evasão escolar**
- Materiais em bom estado são descartados desnecessariamente

### A Solução

Uma plataforma que conecta:
- **Doadores**: Pessoas com materiais escolares em bom estado para doar
- **Receptores**: Estudantes e famílias que precisam desses materiais
- **Pontos de Coleta**: Locais parceiros que facilitam a logística

---

## 🌟 Importância da Experiência do Usuário (UX)

Um bom design de interface vai muito além da estética; ele tem o poder de democratizar o acesso à tecnologia e impactar positivamente a vida das pessoas como um todo. No mundo real, sistemas com uma UX bem planejada reduzem a carga cognitiva do usuário (redução de stress mental), evitam frustrações e tornam a realização de tarefas complexas algo intuitivo e acessível para todos, independentemente do seu nível de letramento digital (seja iniciante ou avançado). No contexto do **Mochila Cheia**, uma UX acolhedora e acessível é fundamental para garantir que famílias em situação de vulnerabilidade consigam solicitar materiais sem barreiras tecnológicas, enquanto incentiva doadores a concluírem o processo de doação de forma rápida e segura. Um sistema que busca a todo modo não parecer algo complicado.

---

## 📌 Contextualização do Projeto

* **Qual é o problema que a solução resolve?**
A plataforma resolve a dificuldade de famílias de baixa renda em arcar com os altos custos de materiais escolares (que impactam 85% dos orçamentos familiares e vêm aumentando ano após ano), combatendo o descarte desnecessário de materiais em bom estado e ajudando a mitigar a evasão escolar por falta de recursos básicos, além da questão ambiental que, mesmo pequena, é extremamente importante.

* **Qual é o objetivo do sistema?**
Criar uma ponte logística eficiente, segura e confiável entre pessoas que possuem materiais escolares para doar e os estudantes que necessitam desses itens, utilizando pontos de coleta parceiros para facilitar o processo. Buscando unir a disponibilidade de uns e a necessidade de outros.

* **Como o sistema funciona (visão geral)?**
O sistema conecta três perfis: Doadores (que cadastram itens disponíveis), Receptores (que buscam e solicitam itens) e Moderadores. Através de uma busca inteligente e um chat integrado, as partes combinam a entrega utilizando pontos de coleta parceiros, transmitindo confiança ao processo como um todo.

* **Quais tecnologias foram utilizadas?**
Para a prototipação e design de interfaces (foco desta etapa), utilizamos o **Figma**. O back-end e a estrutura lógica utilizam Python 3.10+, SQLite/PostgreSQL e controle de versão via Git/GitHub.

* **Como executar ou utilizar a aplicação?**
O protótipo de alta fidelidade pode ser acessado e navegado diretamente através do link público do Figma: [Acessar Protótipo no Figma](https://www.figma.com/design/VTX9EUtbKb7ZPAQW5SR7Ha/Mochila-Cheia---Wireframes?node-id=0-1&t=ZPmXkBwTpCOOfYV0-1). Para executar o código do backend localmente, basta clonar o repositório, instalar as dependências via `requirements.txt` e executar `python main.py` na pasta `src`.

* **Quais decisões foram tomadas ao longo do desenvolvimento?**
Durante o design, priorizamos a acessibilidade (contraste 4.5:1 da WCAG 2.1) e a usabilidade (aplicando as Heurísticas de Nielsen). Optamos por uma navegação via *bottom tab* para facilitar o uso em dispositivos móveis, criamos *badges* de status para dar visibilidade clara sobre a situação das doações e focamos em formulários com validação imediata para prevenir erros do usuário.

---

## ✨ Funcionalidades Principais (MVP)

| Funcionalidade | Descrição |
|----------------|-----------|
| **Cadastro de Usuários** | Perfis para Doadores, Receptores e Moderadores |
| **Publicação de Itens** | Cadastro de materiais com fotos, descrição e estado |
| **Busca Inteligente** | Filtros por categoria, localização e disponibilidade |
| **Sistema de Moderação** | Aprovação de itens antes de ficarem disponíveis |
| **Solicitação de Itens** | Receptores podem solicitar itens disponíveis |
| **Chat Integrado** | Comunicação entre doadores e receptores |
| **Notificações** | Alertas sobre solicitações e atualizações |

---

## 🔧 Tecnologias Utilizadas

| Tecnologia | Uso | Por que escolhemos |
|------------|-----|--------------------|
| **Python 3.10+** | Linguagem principal | Sintaxe clara, ideal para a equipe evoluir junta e para o contexto acadêmico |
| **Flask 3** | Framework web (rotas, sessões, templates) | Leve e explícito: cada camada do MVC fica visível, sem "mágica" de frameworks maiores |
| **Flasgger / Swagger** | Documentação interativa da API (`/apidocs`) | Gera interface visual OpenAPI a partir da especificação `apispec_1.json` para testar endpoints |
| **Jinja2** | Motor de templates das telas | Integrado ao Flask, permite reutilizar layout base e componentes entre as páginas |
| **Tailwind CSS** | Estilização da interface | Agilizou a tradução dos protótipos do Figma para telas responsivas mobile-first |
| **SQLite** | Banco de dados do MVP | Zero configuração: o banco é criado por script e roda em qualquer máquina |
| **PostgreSQL** | Banco para produção (futuro) | Caminho natural de evolução mantendo o mesmo SQL |
| **bcrypt** | Hash de senhas | Padrão de mercado para armazenar credenciais com segurança |
| **pytest** | Testes unitários dos modelos | Rápido de escrever e de rodar a cada mudança |
| **Playwright** | Teste end-to-end no navegador | Valida o fluxo real (publicar → moderar → solicitar) e gera os prints de evidência |
| **Git/GitHub** | Controle de versão e repositório | Trabalho em paralelo da equipe com histórico rastreável |

### Dependências Python

```
Flask>=3.0.0
flasgger>=0.9.7
dataclasses-json>=0.6.0
python-dateutil>=2.8.2
bcrypt>=4.0.0
pytest>=7.4.0
```

---

## 📁 Estrutura do Projeto

```
mochila-cheia/
├── README.md                 # Este arquivo
├── requirements.txt          # Dependências Python
├── src/
│   ├── __init__.py
│   ├── models/               # Classes de domínio
│   │   ├── __init__.py
│   │   ├── usuario.py        # Classe Usuario
│   │   ├── item.py           # Classe Item
│   │   ├── solicitacao.py    # Classe Solicitacao
│   │   ├── ponto_coleta.py   # Classe PontoDeColeta
│   │   ├── categoria.py      # Classe Categoria
│   │   └── mensagem.py       # Classe Mensagem
│   ├── web/                  # Camada web (Blueprints, Repositórios, Templates)
│   └── main.py               # Demonstração do sistema
├── database/
│   ├── schema.sql            # DDL - Projeto Físico
│   └── seed.sql              # Dados de exemplo
├── docs/
│   ├── apispec_1.json        # Especificação OpenAPI / Swagger 2.0
│   ├── EP1_Relatorio.md      # Relatório EP1 (POO)
│   ├── EP2_Relatorio.md      # Relatório EP2 (Banco)
│   ├── EP3_Relatorio.md      # Relatório EP3 (IHC)
│   ├── EP3_Sitemap.md        # Sitemap do MVP
│   ├── diagramas/            # Diagramas do projeto
│   │   ├── DiagramaCasoDeUso.md
│   │   └── derMC.drawio
│   └── docs2025/             # Documentos das sprints anteriores
└── tests/
    └── test_models.py        # Testes unitários
```

---

## 🚀 Como Executar

### 1. Clone o repositório

```bash
git clone https://github.com/chico-piaba/mochila-cheia.git
cd mochila-cheia
```

### 2. Crie um ambiente virtual (opcional, mas recomendado)

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Crie o banco de dados com dados de exemplo

```bash
flask --app run init-db
```

### 5. Execute a aplicação web

```bash
flask --app run run --debug
```

Acesse **http://127.0.0.1:5000** no navegador (recomendamos o modo responsivo/celular do DevTools — o design é mobile-first) ou **http://127.0.0.1:5000/apidocs** para explorar a documentação interativa da API via Swagger UI.

### 6. Acesse com os usuários de exemplo

A senha de todos é `senha123`:

| Perfil | E-mail |
|--------|--------|
| Doadora | `maria.silva@email.com` |
| Receptor | `joao.pedro@email.com` |
| Moderador | `admin@mochilacheia.com` |

### (Opcional) Demonstração de console dos modelos

A fase anterior do projeto incluiu uma demonstração das classes via terminal:

```bash
cd src && python main.py
```

### (Opcional) Rodar os testes

```bash
python -m pytest tests --ignore=tests/e2e   # testes unitários + API (51)
python tests/e2e/teste_playwright.py        # e2e (requer app rodando na porta 5001)
```

---

## 🔁 Integração Contínua (CI/CD)

> Feito na disciplina **ADS0024 — Integração de Sistemas** (Estudo Guiado 01),
> aplicando a esteira ao projeto da equipe em vez da API de exemplo.

A cada `push` ou pull request na `main`, o GitHub Actions
(`.github/workflows/ci-pipeline.yml`) executa, num Runner `ubuntu-latest`:

| # | Etapa | Se falhar… |
|---|---|---|
| 1–3 | Checkout, Python 3.12, `pip install -r requirements-dev.txt` | — |
| 4 | **Lint** com `flake8` (regras em `.flake8`) | os testes nem rodam |
| 5 | **Testes** com `pytest` (`tests/test_models.py` + `tests/test_web.py`) | a imagem nem é construída |
| 6 | **Build** da imagem Docker | — |
| 7 | **Teste de fumaça**: sobe o contêiner e chama `/api/saude` | — |
| CD | Só em push na `main` e com o CI verde: publica a imagem no **GHCR** (`ghcr.io/chico-piaba/mochila-cheia`, tags `latest` e sha) | — |

As rotas `/api/saude` e `/api/resumo` (`src/web/blueprints/api.py`) são o
equivalente, no Mochila Cheia, da rota `/api/soma` do roteiro.

**Rodar a esteira na sua máquina:**

```bash
pip install -r requirements-dev.txt
flake8 . && pytest -v
docker build -t mochila-cheia .
docker run -d -p 5000:5000 --name mochila mochila-cheia
curl http://localhost:5000/api/saude     # {"servico":"mochila-cheia","status":"ok"}
```

Na primeira subida o contêiner cria o banco a partir de `schema.sql` +
`seed.sql` (`docker/entrypoint.sh`); para manter os dados entre execuções,
monte um volume em `/app/data`.

---

## 🔌 Arquitetura, Documentação e Cobertura da API

Além da interface web mobile-first, o **Mochila Cheia** tem uma **API RESTful em JSON**, em um blueprint próprio (`src/web/blueprints/api.py`, prefixo `/api`). Ela reaproveita a mesma arquitetura em camadas do site: a rota valida a requisição, o repositório (`ItemRepository`, `CategoriaRepository`, `UsuarioRepository`) fala com o SQLite, e as regras de negócio continuam valendo: **item publicado pela API também passa pela moderação** antes de aparecer no catálogo.

### Documentação Interativa (Swagger UI)

Com a aplicação em execução, a especificação OpenAPI completa pode ser lida **e testada** no navegador pela rota **`/apidocs`**:

* **URL local:** `http://127.0.0.1:5000/apidocs`
* **Arquivo de especificação:** [`docs/api/apispec_1.json`](docs/api/apispec_1.json) (Swagger 2.0, servido pelo Flasgger também em `/apispec_1.json`)
* **Como testar rotas protegidas pelo Swagger:** abra `POST /api/sessao` → *Try it out* → envie o usuário de exemplo. O navegador guarda o cookie de sessão e as chamadas seguintes (`POST`, `PUT`, `DELETE` em `/api/itens`) já saem autenticadas.

> 📸 **Captura de Tela da Documentação Swagger (`/apidocs`):**
>
> ![Documentação Swagger UI - /apidocs](docs/evidencias/swagger-apidocs.png)

### 1. Rotas da API RESTful

| Método | Rota | Autenticação | O que faz | Respostas |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/saude` | — | Health check usado pelo Docker e pela esteira de CI/CD | `200` |
| `GET` | `/api/resumo` | — | Indicadores gerais da plataforma (doadores, receptores, itens, doações, pontos) | `200` |
| `POST` | `/api/sessao` | — | Login por JSON; devolve o usuário e o cookie de sessão | `200`, `400`, `401` |
| `DELETE` | `/api/sessao` | — | Logout (idempotente) | `204` |
| `GET` | `/api/categorias` | — | Categorias aceitas ao publicar um item | `200` |
| `GET` | `/api/itens` | — | Lista os itens do catálogo. Filtros: `?status=disponivel\|reservado\|doado` e `?categoria=Livros` | `200`, `400` |
| `GET` | `/api/itens/{id}` | — | Detalhe de um item | `200`, `404` |
| `POST` | `/api/itens` | sessão | Publica um item (nasce `pendente_moderacao`) | `201` + `Location`, `400`, `401`, `422` |
| `PUT` | `/api/itens/{id}` | sessão (dono) | Substitui título, descrição, categoria e estado do item | `200`, `401`, `403`, `404`, `409`, `422` |
| `DELETE` | `/api/itens/{id}` | sessão (dono ou moderador) | Remove o item | `204`, `401`, `403`, `404`, `409` |

As demais rotas do sistema (telas HTML de autenticação, itens, solicitações, mensagens, moderação, notificações e pontos de coleta) também estão descritas no mesmo Swagger, em tags separadas. São **46 operações em 36 caminhos**.

### 2. Uso dos Métodos HTTP e dos Códigos de Status

Cada método foi escolhido pela semântica que o HTTP define para ele:

* **`GET`**: só leitura, seguro e idempotente. Pode ser repetido e guardado em cache sem efeito colateral (`/api/itens`, `/api/itens/{id}`, `/api/categorias`, `/api/resumo`).
* **`POST`**: cria um recurso novo, cujo id é o servidor que decide. Por isso responde **`201 Created`** com o cabeçalho **`Location: /api/itens/{id}`** apontando para o recurso criado. `POST /api/sessao` cria uma sessão.
* **`PUT`**: **substitui** a representação do item. O cliente envia todos os campos editáveis (não é atualização parcial) e enviar o mesmo corpo duas vezes dá o mesmo resultado (idempotente).
* **`DELETE`**: remove o recurso e responde **`204 No Content`**. `DELETE /api/sessao` também é idempotente: encerrar uma sessão que já não existe continua respondendo `204`.

E os erros também falam HTTP. Todos vêm em JSON no formato `{"erro": "mensagem"}`:

| Status | Quando acontece |
| :--- | :--- |
| `400 Bad Request` | corpo ausente ou que não é JSON; filtro de status inválido |
| `401 Unauthorized` | rota protegida sem sessão; senha errada no login |
| `403 Forbidden` | usuário logado, mas não é o dono do item (nem moderador, no caso do `DELETE`) |
| `404 Not Found` | item inexistente, **ou ainda não aprovado pela moderação** para quem não é o dono nem moderador |
| `405 Method Not Allowed` | método não suportado na rota (ex.: `PATCH`). Traz o cabeçalho `Allow` com os métodos válidos |
| `409 Conflict` | tentar editar ou excluir um item **reservado ou doado**: já existe uma doação em andamento ligada a ele |
| `422 Unprocessable Entity` | JSON bem formado mas inválido: título com menos de 3 caracteres, categoria inexistente, estado de conservação fora da lista |

**Decisões de projeto, e por quê:**
* **Autenticação por cookie de sessão** (`POST /api/sessao`) e não por token: o site já usava a sessão Flask, e reaproveitá-la garante que a mesma regra de acesso valha nas telas e na API. Um token JWT fica como evolução para clientes móveis.
* **Itens pendentes respondem `404`, e não `403`, para estranhos**: devolver `403` confirmaria que o item existe. O dono e os moderadores enxergam normalmente (é assim que a fila de moderação funciona).
* **`409` em itens reservados/doados**: o schema apaga em cascata as solicitações de um item excluído. Bloquear a exclusão nesse caso preserva o histórico da doação.
* **`categoria` por nome exato**: as telas aceitam correspondência aproximada e caem em "Outros", mas numa API isso esconderia erros do cliente. Por isso ela responde `422` e aponta para `GET /api/categorias`.

### 3. Como Testar a API

**Testes automatizados.** A suíte sobe a aplicação contra um banco temporário e exercita o ciclo `POST → GET → PUT → DELETE` e cada código de erro da tabela acima (classes `TestApi*` em [`tests/test_web.py`](tests/test_web.py)):

```bash
python -m pytest tests --ignore=tests/e2e -v
```

A esteira de CI roda esses mesmos testes a cada push, antes de construir a imagem Docker.

**Manualmente, com `curl`.** Com a aplicação rodando (ver [Como Executar](#-como-executar)), em outro terminal. O arquivo `cookies.txt` guarda a sessão entre um comando e outro:

**Exemplo 1: listar os itens disponíveis de uma categoria**
```bash
curl "http://127.0.0.1:5000/api/itens?categoria=Mochilas"
```
*Resposta (`200 OK`):*
```json
[
  {
    "categoria": "Mochilas",
    "descricao": "Mochila em ótimo estado, pouco usada. Ideal para ensino fundamental. Tem compartimentos para garrafa e estojo.",
    "doador": { "id": 1, "nome": "Maria Silva Santos" },
    "estado_conservacao": "pouco_usado",
    "estado_rotulo": "Seminovo",
    "foto_url": "/static/img/seed/mochila_azul.svg",
    "id": 1,
    "localizacao": "Fortaleza, CE - Aldeota",
    "status": "disponivel",
    "titulo": "Mochila Escolar Azul"
  }
]
```

**Exemplo 2: entrar como a doadora de exemplo**
```bash
curl -c cookies.txt -X POST http://127.0.0.1:5000/api/sessao \
  -H "Content-Type: application/json" \
  -d '{"email": "maria.silva@email.com", "senha": "senha123"}'
```
*Resposta (`200 OK`):*
```json
{ "id": 1, "nome": "Maria Silva Santos", "tipo": "doador" }
```

**Exemplo 3: publicar um item**
```bash
curl -i -b cookies.txt -X POST http://127.0.0.1:5000/api/itens \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Estojo Duplo Vermelho", "descricao": "Estojo com dois zíperes, sem rasgos.", "categoria": "Estojos", "estado_conservacao": "pouco_usado"}'
```
*Resposta (`201 Created`, com `Location: /api/itens/9`):*
```json
{
  "categoria": "Estojos",
  "descricao": "Estojo com dois zíperes, sem rasgos.",
  "doador": { "id": 1, "nome": "Maria Silva Santos" },
  "estado_conservacao": "pouco_usado",
  "estado_rotulo": "Seminovo",
  "foto_url": null,
  "id": 9,
  "localizacao": null,
  "status": "pendente_moderacao",
  "titulo": "Estojo Duplo Vermelho"
}
```

**Exemplo 4: atualizar o item (`PUT` envia todos os campos)**
```bash
curl -b cookies.txt -X PUT http://127.0.0.1:5000/api/itens/9 \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Estojo Duplo Azul", "descricao": "Estojo com dois zíperes, sem rasgos.", "categoria": "Estojos", "estado_conservacao": "usado"}'
```
*Resposta (`200 OK`):* o item com `"titulo": "Estojo Duplo Azul"` e `"estado_conservacao": "usado"`.

**Exemplo 5: dado inválido**
```bash
curl -b cookies.txt -X PUT http://127.0.0.1:5000/api/itens/9 \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Estojo", "categoria": "Naves", "estado_conservacao": "usado"}'
```
*Resposta (`422 Unprocessable Entity`):*
```json
{ "erro": "Categoria inexistente. Consulte GET /api/categorias." }
```

**Exemplo 6: excluir o item e encerrar a sessão**
```bash
curl -i -b cookies.txt -X DELETE http://127.0.0.1:5000/api/itens/9   # 204 No Content
curl -b cookies.txt http://127.0.0.1:5000/api/itens/9                # 404 {"erro": "Item não encontrado."}
curl -i -b cookies.txt -X DELETE http://127.0.0.1:5000/api/sessao    # 204 No Content
```

**Exemplo 7: indicadores e health check**
```bash
curl http://127.0.0.1:5000/api/resumo
```
*Resposta (`200 OK`, com o banco de exemplo):*
```json
{
  "doacoes_concluidas": 1,
  "itens_disponiveis": 4,
  "itens_doados": 1,
  "pontos_ativos": 4,
  "total_doadores": 3,
  "total_receptores": 3
}
```
`GET /api/saude` responde `{"servico": "mochila-cheia", "status": "ok"}` sem consultar o banco: é o que o Docker e a esteira usam para saber se o contêiner subiu.

> O id `9` dos exemplos é o que o banco de exemplo gera para o primeiro item novo; use o id devolvido no seu `POST`.

---

## 💡 Possíveis Usos da Nossa API

Além de sustentar o funcionamento interno do **Mochila Cheia**, a abertura e expansão dos endpoints da nossa API permitem conectar o projeto diretamente a problemas reais de pessoas, instituições e negócios locais:

* **Painéis de Transparência para Secretarias de Educação e Prefeituras:** Gestores públicos podem consumir o endpoint `/api/resumo` (e futuras rotas agregadas por bairro ou categoria) para exibir em portais municipais, em tempo real, quantos estudantes foram atendidos e quais materiais escolares estão em maior falta antes do início do ano letivo.
* **Integração com Papelarias e Comércios Locais (Pontos de Coleta):** Pequenas papelarias ou livrarias parceiras podem integrar seus sistemas de frente de caixa (PDV) ou sites institucionais à API: quando um cliente deixa material no balcão, o próprio sistema da loja o cadastra com `POST /api/itens` (que segue para a moderação como qualquer doação) e, se o material não estiver em condições de doação, o retira com `DELETE /api/itens/{id}` antes de alguém reservá-lo. Isso atrai fluxo de clientes e fortalece ações de responsabilidade social.
* **Automação de Campanhas em ONGs e Associações de Bairro:** Organizações comunitárias que já possuem sites próprios ou bots no WhatsApp/Telegram podem consultar `GET /api/itens?categoria=Livros` (ou qualquer outra categoria de `GET /api/categorias`) para divulgar automaticamente listas atualizadas de materiais às famílias cadastradas, sem precisar operar duas plataformas manualmente.
* **Aplicativos Móveis Nativos e Acessibilidade Assistiva:** Desenvolvedores externos ou projetos de extensão podem usar os endpoints REST da API para criar interfaces alternativas — como um aplicativo Android leve offline-first ou um assistente por voz — voltadas a famílias com acesso limitado à internet ou baixa familiaridade com navegadores web.
* **Monitoramento de Metas ESG para Empresas Doadoras:** Empresas que doam excedentes de estoque ou patrocinam kits escolares podem conectar suas ferramentas de BI (*Business Intelligence*) aos endpoints estatísticos da API para auditar o impacto social gerado e compor relatórios anuais de sustentabilidade.

---

## 📸 Demonstração do MVP

O fluxo completo — doadora publica → moderador aprova → receptor
solicita → chat → aceite — está gravado em vídeo em
[`docs/evidencias/demo-mochila-cheia.mp4`](docs/evidencias/demo-mochila-cheia.mp4).
Os prints abaixo são gerados automaticamente pelo teste end-to-end
(Playwright) navegando a aplicação real:

| Vitrine (Home) | Publicar Item | Fila de Moderação |
|---|---|---|
| ![Vitrine com itens disponíveis](docs/evidencias/playwright/03-home-busca.png) | ![Formulário de publicação](docs/evidencias/playwright/05-publicar-form.png) | ![Fila do moderador](docs/evidencias/playwright/07-fila-moderacao.png) |

| Minhas Solicitações | Chat | Pontos de Coleta |
|---|---|---|
| ![Solicitações do receptor](docs/evidencias/playwright/11-minhas-solicitacoes.png) | ![Conversa entre doador e receptor](docs/evidencias/playwright/15-mensagens-chat.png) | ![Detalhe do ponto de coleta](docs/evidencias/playwright/20-pontos-detalhe.png) |

As 20 telas capturadas estão em [`docs/evidencias/playwright/`](docs/evidencias/playwright/).

---

## 🧑‍💻 Processo de Desenvolvimento

**Divisão de tarefas.** A equipe se organizou em duas frentes que
trabalharam em paralelo: *Arquitetura/Backend* (Rodrigo, Júlio e
Gabriela — modelagem do banco, blueprints, repositórios e regras de
negócio) e *IHC/UX* (Robson, Maria e Lucas — protótipos no Figma,
templates das telas e acessibilidade). A arquitetura em camadas foi
decidida justamente para que as frentes não conflitassem: quem fazia
telas não tocava em SQL, e quem fazia backend não tocava em layout.

**Versionamento.** O desenvolvimento aconteceu na branch `main` com
commits pequenos e descritivos por etapa (`feat:`, `test:`, `docs:`),
representando a evolução real: protótipos → backend do fluxo de doação
→ integração das telas → testes e evidências.

**Dificuldades e soluções.**
- *Integração frontend/backend:* os templates vindos do protótipo
  usavam dados estáticos (imagens e textos de exemplo "hardcoded").
  A solução foi criar a camada de repositórios e revisar tela por tela
  ligando cada elemento ao banco — o teste e2e com Playwright foi criado
  para provar que nenhuma tela ficou "de mentira".
- *Fotos dos itens:* as URLs de exemplo do seed não existiam e as
  imagens apareciam quebradas. Resolvemos com imagens locais versionadas
  no repositório e upload real de fotos com validação de extensão.
- *Segurança do fluxo:* para evitar conteúdo indevido, decidimos que
  nenhum item publicado aparece na vitrine sem passar pela fila de
  moderação — regra garantida no repositório de itens e coberta pelo
  teste e2e.

---

## 🤝 [Componente Extensionista] Como Utilizar a Aplicação

**Como acessar.** Qualquer pessoa pode abrir o endereço da aplicação no
navegador do celular ou do computador — não é preciso instalar nada. A
vitrine de itens é pública; para doar ou solicitar basta criar uma conta
gratuita com nome e e-mail.

**Como usar as principais funções.**
- *Quero doar:* crie a conta, toque no botão **+**, preencha título,
  categoria, estado de conservação, descrição e anexe uma foto. Seu item
  passa por uma rápida moderação e entra na vitrine.
- *Preciso de material:* navegue pela vitrine ou filtre por categoria,
  abra o item e toque em **Solicitar Item**. Acompanhe o pedido em
  "Minhas Solicitações".
- *Combinar a entrega:* quando o doador aceita, vocês conversam pelo
  chat interno — sem precisar trocar telefone — e podem combinar a
  retirada em um ponto de coleta parceiro (escolas e bibliotecas
  cadastradas no app, com endereço e horário).

**Qual problema resolve.** O material escolar pesa no orçamento da
maioria das famílias brasileiras, e ao mesmo tempo mochilas, livros e
uniformes em bom estado são jogados fora. A aplicação faz essa ponte:
transforma o que sobra na casa de uns no que falta na casa de outros.

**Quem pode se beneficiar.**
- Famílias de baixa renda que não conseguem comprar o material completo;
- Doadores que querem dar destino útil a materiais parados;
- Escolas públicas e bibliotecas, que ganham papel ativo como pontos de
  coleta da comunidade;
- ONGs e projetos sociais, que podem usar a plataforma para organizar
  campanhas de arrecadação.

**Cenários reais de uso.** No início do ano letivo, uma escola pública
pode se cadastrar como ponto de coleta e concentrar doações da
vizinhança para as famílias dos alunos. Uma família cujo filho trocou de
etapa escolar pode doar o uniforme e os livros do ano anterior em vez de
descartá-los. Em situações de emergência — como enchentes que destroem
material escolar — a plataforma permite direcionar rapidamente doações
para as famílias atingidas.

**Impacto esperado.** Além do alívio direto no orçamento das famílias e
da redução do desperdício, acreditamos que o principal impacto é na
permanência escolar: uma criança com mochila, caderno e uniforme tem
uma barreira a menos para continuar estudando.

---

## 📦 Classes do Sistema

### Diagrama de Classes Simplificado

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Usuario   │     │  Categoria  │     │ PontoColeta │
├─────────────┤     ├─────────────┤     ├─────────────┤
│ id_usuario  │     │ id_categoria│     │ id_ponto    │
│ nome        │     │ nome        │     │ nome        │
│ email       │     │ descricao   │     │ endereco    │
│ tipo_usuario│     └─────────────┘     │ horario     │
└─────────────┘             │           └─────────────┘
      │                     │
      │        ┌────────────┴────────────┐
      │        │                         │
      ▼        ▼                         │
┌─────────────────┐                      │
│      Item       │◄─────────────────────┘
├─────────────────┤
│ id_item         │
│ titulo          │
│ estado          │
│ status          │
│ doador          │──────► Usuario (composição)
│ categoria       │──────► Categoria (composição)
└─────────────────┘
        │
        │
        ▼
┌─────────────────┐     ┌─────────────────┐
│   Solicitacao   │     │    Mensagem     │
├─────────────────┤     ├─────────────────┤
│ id_solicitacao  │     │ id_mensagem     │
│ item            │     │ remetente       │
│ solicitante     │     │ destinatario    │
│ doador          │     │ conteudo        │
│ status          │     │ solicitacao     │
└─────────────────┘     └─────────────────┘
```

### Princípios de POO Aplicados

| Princípio | Aplicação no Projeto |
|-----------|---------------------|
| **Encapsulamento** | Atributos privados (`_nome`) com acesso via `@property` |
| **Abstração** | Classes modelam entidades do mundo real (Usuario, Item) |
| **Composição** | Item contém referência a Usuario (doador) e Categoria |
| **Agregação** | Solicitação referencia Item e Usuario (podem existir independentemente) |

---

## 🗄️ Banco de Dados

### Modelo Entidade-Relacionamento

```
USUARIO (1) ──────────────── (N) ITEM
    │                              │
    │                              │
    └─── (1) ─── SOLICITACAO ─── (N) ───┘
                     │
                     │
                MENSAGEM (N)
```

### Tabelas Principais

| Tabela | Descrição |
|--------|-----------|
| `USUARIO` | Doadores, receptores e moderadores |
| `CATEGORIA` | Tipos de materiais escolares |
| `ITEM` | Materiais disponíveis para doação |
| `SOLICITACAO` | Pedidos de itens por receptores |
| `MENSAGEM` | Chat entre usuários |
| `PONTO_COLETA` | Locais parceiros |
| `NOTIFICACAO` | Alertas do sistema |

---

## 🖼️ Wireframe e Sitemap do MVP

O wireframe e o sitemap foram desenvolvidos no EP3 com foco em **IHC (Interação Humano-Computador)**, aplicando princípios de usabilidade (Heurísticas de Nielsen) e acessibilidade (WCAG 2.1).

### Sitemap — Visão Geral da Navegação

A plataforma possui 3 fluxos de navegação, um para cada perfil de usuário:

| Perfil | Telas Principais | Objetivo |
|--------|-----------------|----------|
| **Doador** | Home, Cadastrar Item, Meus Itens, Solicitações Recebidas, Mensagens | Publicar itens e gerenciar solicitações de doação |
| **Receptor** | Home (Busca), Detalhes do Item, Minhas Solicitações, Pontos de Coleta, Mensagens | Encontrar e solicitar materiais escolares |
| **Moderador** | Painel, Fila de Moderação, Revisar Item | Garantir a qualidade dos itens publicados |

> 📄 Sitemap completo com diagramas: [`docs/EP3_Sitemap.md`](docs/EP3_Sitemap.md)

### Princípios de Design Aplicados

| Área | Referência | Exemplos no Projeto |
|------|-----------|---------------------|
| **Usabilidade** | 10 Heurísticas de Nielsen | Badges de status, navegação por bottom tab, validação de formulários, confirmação de ações |
| **Acessibilidade** | WCAG 2.1 (Níveis A e AA) | Contraste 4.5:1, textos alternativos, alvos de toque 48x48dp, hierarquia de títulos |

> 📄 Justificativas detalhadas: [`docs/EP3_Relatorio.md`](docs/EP3_Relatorio.md)

---

## 🌍 [Componente Extensionista] Possíveis Usos da Nossa Solução

A plataforma **Mochila Cheia** foi idealizada para a doação de material escolar, mas seu modelo de intermediação logística pode ser expandido para resolver outros problemas reais, beneficiando diversas comunidades e negócios.

### 1. Apoio a Vítimas de Desastres Naturais

Em situações de emergência, como enchentes ou deslizamentos, a plataforma poderia ser adaptada para se tornar um canal centralizado de doações de itens essenciais (roupas, alimentos não perecíveis, água, kits de higiene). ONGs e a Defesa Civil poderiam atuar como "Pontos de Coleta" verificados, garantindo que as doações cheguem rapidamente a quem mais precisa e evitando o caos logístico comum nessas situações.

### 2. Logística Reversa para Pequenos Negócios

Pequenas empresas e e-commerces enfrentam altos custos com a logística reversa (devolução de produtos). A plataforma poderia ser usada para criar uma rede de "pontos de devolução" em comércios locais (padarias, farmácias). Um cliente que precisa devolver um produto poderia simplesmente deixá-lo no ponto mais próximo, e a plataforma notificaria a empresa para organizar a coleta de múltiplos itens de uma só vez, otimizando rotas e reduzindo custos de transporte.

### 3. Doação de Equipamentos para ONGs e Escolas Públicas

Escolas e organizações sociais frequentemente precisam de equipamentos específicos (computadores, projetores, instrumentos musicais) que empresas ou pessoas físicas têm disponíveis para doação. A plataforma poderia ter uma área dedicada para "listas de desejos", onde instituições publicam suas necessidades. Doadores poderiam consultar essas listas e oferecer exatamente o que é preciso, garantindo que a ajuda seja direcionada e efetiva.

### 4. Banco de Livros Comunitário

Bibliotecas comunitárias e escolas públicas poderiam usar a plataforma para criar um sistema de empréstimo e doação de livros. Moradores doariam livros que não usam mais, e estudantes poderiam solicitá-los para leitura ou pesquisa, devolvendo depois para que outros também possam usar.

> Esses exemplos demonstram o potencial da solução como uma ferramenta flexível para fortalecer a **economia circular** e as **redes de solidariedade**.

---

## 📚 [Componente Extensionista] O que é Projeto Físico de Banco de Dados

### Para quem está começando a programar

O **Projeto Físico de Banco de Dados** é a etapa onde transformamos o modelo conceitual (aqueles diagramas com caixas e linhas) em algo que o computador realmente entende: tabelas, colunas e regras.

### Analogia Simples

Imagine que você vai construir uma casa:

1. **Modelo Conceitual** = O rascunho no papel (quantos quartos, onde fica a cozinha)
2. **Modelo Lógico** = A planta técnica (medidas, posição das portas)
3. **Modelo Físico** = A construção real (tijolos, cimento, encanamento)

No banco de dados, o **Projeto Físico** é como construir a casa de verdade. Definimos:

- **Tabelas**: Como organizar os dados (como as divisões dos cômodos)
- **Tipos de dados**: Se um campo guarda texto, número ou data
- **Chaves primárias**: O "CPF" de cada registro (identificação única)
- **Chaves estrangeiras**: Como as tabelas se conectam
- **Índices**: Atalhos para encontrar dados mais rápido

### Por que isso é importante?

| Motivo | Explicação |
|--------|------------|
| **Performance** | Um banco bem projetado responde rápido |
| **Segurança** | Regras impedem dados errados ou duplicados |
| **Manutenção** | Código organizado é mais fácil de atualizar |
| **Escalabilidade** | O sistema cresce sem quebrar |

### Exemplo Prático

No nosso projeto, a tabela `ITEM` precisa saber quem é o doador. Em vez de repetir o nome do doador em cada item (o que seria um desperdício), usamos uma **chave estrangeira** que aponta para a tabela `USUARIO`:

```sql
CREATE TABLE ITEM (
    id_item INTEGER PRIMARY KEY,
    titulo VARCHAR(100) NOT NULL,
    fk_id_doador INTEGER REFERENCES USUARIO(id_usuario)
);
```

Assim, se o doador mudar de nome, atualizamos em um único lugar!

> **Dica para estudantes**: Pratique criando pequenos bancos de dados para seus projetos pessoais. Comece simples e vá adicionando complexidade conforme aprende.

---

## 🎨 [Componente Extensionista] Como Prototipar um Wireframe?

Se você está começando a programar ou criar sistemas agora, pode ficar ansioso para já sair escolhendo cores, fontes e botões bonitos. Mas, antes de decorar a casa, precisamos levantar as paredes. É exatamente para isso que serve um **Wireframe**.

Um wireframe é como o "esqueleto" ou a "planta baixa" "uma ideia abstrata" de um aplicativo ou site. É um desenho visual simples que mostra onde cada elemento (texto, botão, imagem) vai ficar na tela, sem se preocupar com a estética final. Isso se fundamenta mais ainda pois um projeto muito sofisticado nessa fase do projeto, até mesmo inibiria a formulação de novas ideias. 

### Passo a Passo para Prototipar o seu Primeiro Wireframe:

**1. Esqueça as Cores e Imagens (Por enquanto)**
A regra de ouro do wireframe é usar tons de cinza, preto e branco . Use caixas com um "X" no meio para representar onde ficarão as imagens e blocos de linhas para representar textos. O objetivo aqui é focar na **estrutura e navegação**, não no design visual. Algo funcional para passar uma ideia abstrata que sofrerá melhorias. 

**2. Comece no Papel (Baixa Fidelidade)**
A ferramenta mais rápida do mundo é papel e caneta. Desenhe retângulos simulando a tela do celular ou do computador e comece a rabiscar. Onde fica o menu? Onde fica o botão principal? Errou? Amasse e faça outro em segundos. Uma boa ideia que algumas pessoas usam é até mesmo um quadro branco e pincel e caneta.

**3. Vá para o Digital (Média Fidelidade)**
Depois de validar a ideia no papel e passar até mesmo pela fase colaborativa, passe para o computador. Existem ferramentas gratuitas e excelentes para isso, como o **Figma**, **Balsamiq** ou até mesmo o **Excalidraw**. Nelas, você consegue alinhar os elementos perfeitamente e ter uma noção real do tamanho das coisas e até mesmo fazer uma complementação entre eles

**4. Pense na Hierarquia Visual**
O que é mais importante na sua tela? Esse elemento deve ser maior ou estar no topo. Se o objetivo do seu app é fazer doações (como no nosso projeto *Mochila Cheia*), o botão de "Doar Agora" deve ter destaque e ser a primeira coisa que o usuário vê.

**5. Teste o Fluxo**
O wireframe não é apenas uma tela isolada. Desenhe as telas seguintes e ligue-as com setas. "Se o usuário clicar aqui, ele vai para esta tela". Isso ajuda a encontrar becos sem saída ou etapas confusas antes mesmo de escrever a primeira linha de código.

**Por que isso importa?**
Fazer wireframes economiza tempo e dinheiro. É muito mais rápido (e barato) apagar um quadrado no Figma ou no papel do que ter que reescrever horas de código porque o botão ficou no lugar errado e o usuário não conseguiu usar o sistema. 

---

## 🏗️ [Componente Extensionista] O que é Arquitetura de Software?

Para explicar o que é arquitetura de software, gosto de pensar na construção de uma casa. Antes de levantar as paredes ou escolher a cores da tinta, um engenheiro/mestre de obra precisa desenhar a planta. Ele define onde passa a rede elétrica, o encanamento e como os cômodos se conectam para que a casa não desabe no futuro. 

Na programação, a **Arquitetura de Software** é exatamente essa "planta baixa" do sistema. É o planejamento estrutural de como as diferentes partes do código vão se organizar e conversar entre si. 

No caso do nosso projeto, o **Mochila Cheia**, optamos por uma arquitetura dividida em camadas. Por que isso é importante no mundo real? 
1. **Organização e Foco:** Separamos as telas que o usuário vê (Apresentação - HTML/CSS) das regras de negócio (Controle/Domínio - Python) e do banco de dados (Persistência - SQLite).
2. **Trabalho em Equipe:** Com o sistema modularizado, pude focar em traduzir os protótipos do Figma para código e aplicar as "heurísticas" de acessibilidade sem o risco de quebrar a lógica de banco de dados ou as rotas que os outros desenvolvedores da equipe estavam estruturando.
3. **Manutenção:** Se amanhã precisarmos trocar o layout do site inteiro, mexemos apenas na camada visual, sem afetar o "motor" do sistema.

## 🔄 [Componente Extensionista] O que é Integração Contínua (CI)?

Imagine que você está desenvolvendo um projeto com colegas e alguém altera uma parte do código sem perceber que isso pode prejudicar outra funcionalidade. Como descobrir o problema antes que ele chegue até os usuários? É para ajudar a resolver esse tipo de situação que existe a Integração Contínua (CI, do inglês Continuous Integration).

A Integração Contínua é uma prática de desenvolvimento em que as alterações feitas no código são verificadas automaticamente, com frequência. Em vez de depender apenas de testes manuais, podemos configurar ferramentas para analisar o código, executar testes e verificar se a aplicação continua funcionando após cada mudança.

No projeto Mochila Cheia, utilizamos o GitHub Actions para automatizar esse processo. Quando alguém envia alterações (push) ou abre uma solicitação de integração (pull request) direcionada à branch main, o pipeline executa uma sequência de verificações: analisa a qualidade e a sintaxe do código com o Flake8, executa testes automatizados com o Pytest, constrói uma imagem Docker e verifica se o serviço consegue responder a uma requisição de saúde. Se essas etapas forem concluídas com sucesso, alterações enviadas diretamente à main também podem acionar a publicação da imagem no GitHub Container Registry (GHCR).

**Por que isso é importante para quem está aprendendo a programar?**  
**Encontrar erros mais cedo:** o pipeline ajuda a identificar problemas antes que eles se tornem mais difíceis de corrigir.  
**Aprender com o feedback:** mensagens de erro e resultados dos testes ajudam a entender o que precisa ser ajustado no código.  
**Desenvolver com mais confiança:** as verificações automatizadas reduzem o risco de uma alteração prejudicar funcionalidades existentes.  
**Facilitar o trabalho em equipe:** todos podem contribuir para o projeto sabendo que as alterações passam por verificações padronizadas.  
**Adotar boas práticas desde o início:** testes, revisão de código e automação são práticas utilizadas também em projetos profissionais.

A Integração Contínua funciona como uma sequência de verificações automáticas que ajuda a manter o projeto saudável enquanto ele evolui. Para estudantes da UFCA e outras pessoas que estão começando na programação, aprender CI é uma oportunidade de ir além de escrever código: é aprender a verificar, integrar e entregar software com mais qualidade e responsabilidade.

Em resumo, uma boa arquitetura garante que o sistema não apenas funcione no primeiro dia, mas que consiga crescer e receber novas funcionalidades de forma organizada, segura e sustentável no longo prazo.

---

## 👥 Equipe

| Nome | Função |
|------|--------|
| **Rodrigo Lima Diôgo** | Gestão, Comunicação e Arquitetura |
| **Júlio César Batista da Silva** | Backend e Análise de Fluxo |
| **Francisco Robson Paulino Cruz** | IHC/UX |
| **Maria da Conceição Freitas Lopes** | Documentação e IHC/UX |
| **Gabriela Araújo Lourenço** | Backend e Análise de Fluxo |
| **Lucas do Nascimento Souza** | IHC/UX |

### Nota sobre a Evolução da Equipe

Para a fase atual de desenvolvimento (Projeto Integrado III), a equipe foi reestruturada e expandida para 6 membros. Com a integração de novos colegas, o time conseguiu dividir as frentes de trabalho de forma mais eficiente, separando as demandas entre Arquitetura/Backend e IHC/UX. Essa nova formação trouxe mais fôlego para o projeto, garantindo a entrega do protótipo de alta fidelidade e da documentação com maior qualidade.

---

## 📄 Licença

Este projeto foi desenvolvido para fins acadêmicos como parte do **Projeto Integrado III** do curso de Análise e Desenvolvimento de Sistemas da UFCA.

---
