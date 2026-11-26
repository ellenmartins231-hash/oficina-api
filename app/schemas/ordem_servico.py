from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class OrdemServicoCreate(BaseModel):
    descricao: str = Field(min_length=5, max_length=255)
    valor: float = Field(gt=0)
    veiculo_id: int = Field(gt=0)


class OrdemServicoUpdate(BaseModel):
    descricao: str = Field(min_length=5, max_length=255)
    valor: float = Field(gt=0)
    status: str = Field(pattern="^(aberta|concluida)$")
    veiculo_id: int = Field(gt=0)


class OrdemServicoResponse(BaseModel):
    id: int
    descricao: str
    valor: float
    status: str
    data_abertura: datetime
    veiculo_id: int

    model_config = ConfigDict(from_attributes=True)