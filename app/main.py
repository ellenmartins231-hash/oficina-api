from fastapi import FastAPI

from app.db.database import engine, Base
from app.db import models
from app.api.routes import clientes, veiculos, ordens_servico
app = FastAPI(
    title="Oficina API",
    description="API para gerenciamento de uma oficina mecânica",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(clientes.router)
app.include_router(veiculos.router)
app.include_router(ordens_servico.router)

@app.get("/")
def inicio():
    return {
        "mensagem": "Bem-vindo à Oficina API!",
        "status": "online"
    }