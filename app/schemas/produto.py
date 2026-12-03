from pydantic import BaseModel, ConfigDict, Field


class ProdutoCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=120)
    descricao: str = Field(min_length=5, max_length=500)
    categoria: str = Field(min_length=2, max_length=80)
    imagem: str | None = None
    ativo: bool = True


class ProdutoResponse(BaseModel):
    id: int
    nome: str
    descricao: str
    categoria: str
    imagem: str | None
    ativo: bool

    model_config = ConfigDict(from_attributes=True)
