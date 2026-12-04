from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db import models
from app.schemas.feedback import FeedbackCreate, FeedbackResponse

router = APIRouter(prefix="/feedbacks", tags=["Feedbacks"])


@router.get("/", response_model=list[FeedbackResponse])
def listar_feedbacks(db: Session = Depends(get_db)):
    return (
        db.query(models.Feedback)
        .order_by(models.Feedback.data_criacao.desc())
        .all()
    )


@router.post("/", response_model=FeedbackResponse, status_code=201)
def criar_feedback(
    feedback: FeedbackCreate,
    db: Session = Depends(get_db)
):
    novo_feedback = models.Feedback(**feedback.model_dump())

    db.add(novo_feedback)
    db.commit()
    db.refresh(novo_feedback)

    return novo_feedback
