from pydantic import BaseModel, ConfigDict, Field


class VeiculoCatalogoCreate(BaseModel):
    marca: str = Field(default="Chevrolet", max_length=50)
    modelo: str = Field(min_length=2, max_length=50)
    ano: int = Field(ge=1980, le=2100)


class VeiculoCatalogoResponse(BaseModel):
    id: int
    marca: str
    modelo: str
    ano: int

    model_config = ConfigDict(from_attributes=True)