from fastapi import FastAPI
from .database import engine, Base
from .routers import auth, transactions, account

app = FastAPI(
    title="Banking API Assíncrona",
    description="API para gerenciamento de operações bancárias com FastAPI, JWT e SQLAlchemy Assíncrono.",
    version="1.0.0"
)

# Criar as tabelas no banco de dados ao iniciar
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        # Em produção, use ferramentas de migração como Alembic
        await conn.run_sync(Base.metadata.create_all)

# Incluir os roteadores
app.include_router(auth.router)
app.include_router(transactions.router)
app.include_router(account.router)

@app.get("/")
async def root():
    return {"message": "Bem-vindo à API Bancária Assíncrona! Acesse /docs para a documentação."}
