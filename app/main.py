from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import (
    clientes,
    veiculos,
    ordens_servico,
    auth,
    produtos,
    pecas,
    veiculos_catalogo,
    compatibilidades,
    feedbacks
)

from app.db.database import engine, Base
from app.db import models

app = FastAPI(
    title="Oficina API",
    description="API para gerenciamento de uma oficina mecânica",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
   allow_origins=[
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "https://ellenmartins231-hash.github.io"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(clientes.router)
app.include_router(veiculos.router)
app.include_router(ordens_servico.router)
app.include_router(auth.router)
app.include_router(produtos.router)
app.include_router(pecas.router)
app.include_router(veiculos_catalogo.router)
app.include_router(compatibilidades.router)
app.include_router(feedbacks.router)


@app.get("/")
def inicio():
    return {
        "mensagem": "Bem-vindo à Oficina API!",
        "status": "online"
    }
