
from fastapi import FastAPI

app = FastAPI(
    title="Oficina API",
    description="API para gerenciamento de uma oficina mecânica",
    version="1.0.0"
)


@app.get("/")
def inicio():
    return {
        "mensagem": "Bem-vindo à Oficina API!",
        "status": "online"
    }
