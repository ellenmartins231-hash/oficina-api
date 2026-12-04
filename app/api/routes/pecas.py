from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db import models
from app.schemas.peca import PecaCreate, PecaResponse

router = APIRouter(prefix="/pecas", tags=["Peças"])


@router.get("/", response_model=list[PecaResponse])
def listar_pecas(
    nome: str | None = None,
    categoria: str | None = None,
    modelo: str | None = None,
    ano: int | None = None,
    pagina: int = Query(1, ge=1),
    limite: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    consulta = db.query(models.Peca).filter(models.Peca.ativo == True)

    if nome:
        consulta = consulta.filter(
            models.Peca.nome.ilike(f"%{nome}%")
        )

    if categoria:
        consulta = consulta.filter(
            models.Peca.categoria.ilike(f"%{categoria}%")
        )

    if modelo or ano:
        consulta = consulta.join(models.Peca.veiculos)

        if modelo:
            consulta = consulta.filter(
                models.VeiculoCatalogo.modelo.ilike(f"%{modelo}%")
            )

        if ano:
            consulta = consulta.filter(
                models.VeiculoCatalogo.ano == ano
            )

    return (
        consulta.distinct()
        .order_by(models.Peca.nome)
        .offset((pagina - 1) * limite)
        .limit(limite)
        .all()
    )


@router.post("/", response_model=PecaResponse, status_code=201)
def criar_peca(
    peca: PecaCreate,
    db: Session = Depends(get_db)
):
    nova_peca = models.Peca(**peca.model_dump())

    db.add(nova_peca)
    db.commit()
    db.refresh(nova_peca)

    return nova_peca


@router.get("/{peca_id}", response_model=PecaResponse)
def buscar_peca(
    peca_id: int,
    db: Session = Depends(get_db)
):
    peca = db.query(models.Peca).filter(
        models.Peca.id == peca_id
    ).first()

    if not peca:
        raise HTTPException(
            status_code=404,
            detail="Peça não encontrada"
        )

    return peca


@router.put("/{peca_id}", response_model=PecaResponse)
def atualizar_peca(
    peca_id: int,
    dados: PecaCreate,
    db: Session = Depends(get_db)
):
    peca = db.query(models.Peca).filter(
        models.Peca.id == peca_id
    ).first()

    if not peca:
        raise HTTPException(
            status_code=404,
            detail="Peça não encontrada"
        )

    for campo, valor in dados.model_dump().items():
        setattr(peca, campo, valor)

    db.commit()
    db.refresh(peca)

    return peca


@router.delete("/{peca_id}", status_code=204)
def excluir_peca(
    peca_id: int,
    db: Session = Depends(get_db)
):
    peca = db.query(models.Peca).filter(
        models.Peca.id == peca_id
    ).first()

    if not peca:
        raise HTTPException(
            status_code=404,
            detail="Peça não encontrada"
        )

    db.delete(peca)
    db.commit()