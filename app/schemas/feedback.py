from pydantic import BaseModel, ConfigDict, Field


class FeedbackCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    nota: int = Field(ge=1, le=5)
    comentario: str = Field(min_length=5, max_length=500)


class FeedbackResponse(BaseModel):
    id: int
    nome: str
    nota: int
    comentario: str

    model_config = ConfigDict(from_attributes=True)
