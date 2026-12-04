from pydantic import BaseModel, Field


class CompatibilidadeCreate(BaseModel):
    peca_id: int = Field(gt=0)
    veiculo_catalogo_id: int = Field(gt=0)