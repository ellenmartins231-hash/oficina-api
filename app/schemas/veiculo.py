from pydantic import BaseModel, ConfigDict, Field


class VeiculoCreate(BaseModel):
    marca: str = Field(min_length=2, max_length=50)
    modelo: str = Field(min_length=2, max_length=50)
    ano: int = Field(ge=1900, le=2100)
    placa: str = Field(min_length=7, max_length=10)
    cliente_id: int = Field(gt=0)


class VeiculoResponse(BaseModel):
    id: int
    marca: str
    modelo: str
    ano: int
    placa: str
    cliente_id: int

    model_config = ConfigDict(from_attributes=True)