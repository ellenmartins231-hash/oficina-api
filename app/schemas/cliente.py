from pydantic import BaseModel, EmailStr, ConfigDict, Field

class ClienteCreate(BaseModel):
    nome: str = Field(min_length=3, max_length=100)
    email: EmailStr
    telefone: str = Field(min_length=8, max_length=20)
    cpf: str = Field(min_length=11, max_length=14)

class ClienteResponse(BaseModel):
    id: int
    nome: str
    email: EmailStr
    telefone: str
    cpf: str

    model_config = ConfigDict(from_attributes=True)