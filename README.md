# 🏦 API Bancária Assíncrona com FastAPI

Esta é uma API Restful assíncrona desenvolvida com **FastAPI** para gerenciar operações bancárias essenciais, como depósitos, saques e consulta de extratos. O projeto foca em alta performance, segurança via **JWT** e práticas modernas de desenvolvimento backend.

## 🚀 Funcionalidades

-   **Autenticação JWT:** Registro e login de usuários com senhas criptografadas.
-   **Gestão de Contas:** Cada usuário recebe automaticamente uma conta corrente ao se cadastrar.
-   **Operações Bancárias:**
    -   **Depósito:** Adição de saldo à conta.
    -   **Saque:** Retirada de saldo com validação de fundos insuficientes.
    -   **Validação:** Impede operações com valores negativos ou zero.
-   **Extrato Detalhado:** Consulta de saldo atual e histórico completo de transações.
-   **Documentação Automática:** Interface Swagger/OpenAPI interativa para testes.

## 🛠️ Tecnologias Utilizadas

-   **Framework:** [FastAPI](https://fastapi.tiangolo.com/) (Assíncrono)
-   **Banco de Dados:** SQLite com [aiosqlite](https://github.com/omnilib/aiosqlite)
-   **ORM:** [SQLAlchemy](https://www.sqlalchemy.org/) (2.0+)
-   **Validação de Dados:** [Pydantic V2](https://docs.pydantic.dev/)
-   **Segurança:** JWT ([python-jose](https://github.com/mpdavis/python-jose)) e Hashing ([passlib](https://passlib.readthedocs.io/))
-   **Servidor ASGI:** [Uvicorn](https://www.uvicorn.org/)

## 📂 Estrutura do Projeto

```text
├── app/
│   ├── main.py          # Ponto de entrada e configuração do app
│   ├── database.py      # Configuração do banco de dados assíncrono
│   ├── models.py        # Modelos do SQLAlchemy (Tabelas)
│   ├── schemas.py       # Modelos Pydantic (Validação)
│   ├── security.py      # Lógica de autenticação e JWT
│   └── routers/         # Módulos de rotas da API
│       ├── auth.py          # Autenticação e Registro
│       ├── transactions.py  # Depósitos e Saques
│       └── account.py       # Extrato e Saldo
├── requirements.txt     # Dependências do projeto
└── explicacao.md        # Documentação do desafio original
```

## 🔧 Como Instalar e Rodar

1.  **Clone o repositório:**
    ```bash
    git clone <url-do-repositorio>
    cd <pasta-do-projeto>
    ```

2.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Execute a aplicação:**
    ```bash
    uvicorn app.main:app --reload
    ```

4.  **Acesse a API:**
    -   Documentação Swagger: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
    -   Documentação ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## 🔐 Fluxo de Autenticação

1.  **Registrar:** Envie um `POST` para `/auth/register` com `username` e `password`.
2.  **Login:** Envie um `POST` para `/auth/login` (form data) para receber o `access_token`.
3.  **Autorizar:** No Swagger, clique no botão **Authorize** e cole o token. Em requisições manuais, use o header:
    `Authorization: Bearer <seu_token>`

## 📝 Regras de Negócio

-   **Depósito:** Deve ser um valor positivo (`> 0`).
-   **Saque:** Deve ser um valor positivo e não pode exceder o saldo atual da conta.
-   **Segurança:** Apenas usuários autenticados podem realizar transações ou ver extratos.
