from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db import models
from app.schemas.veiculo_catalogo import (
    VeiculoCatalogoCreate,
    VeiculoCatalogoResponse
)

router = APIRouter(
    prefix="/veiculos-catalogo",
    tags=["Veículos do Catálogo"]
)


@router.get("/", response_model=list[VeiculoCatalogoResponse])
def listar_veiculos(
    modelo: str | None = None,
    ano: int | None = None,
    db: Session = Depends(get_db)
):
    consulta = db.query(models.VeiculoCatalogo)

    if modelo:
        consulta = consulta.filter(
            models.VeiculoCatalogo.modelo.ilike(f"%{modelo}%")
        )

    if ano:
        consulta = consulta.filter(
            models.VeiculoCatalogo.ano == ano
        )

    return consulta.order_by(
        models.VeiculoCatalogo.modelo,
        models.VeiculoCatalogo.ano
    ).all()


@router.post("/", response_model=VeiculoCatalogoResponse, status_code=201)
def criar_veiculo(
    veiculo: VeiculoCatalogoCreate,
    db: Session = Depends(get_db)
):
    existente = db.query(models.VeiculoCatalogo).filter(
        models.VeiculoCatalogo.modelo.ilike(veiculo.modelo),
        models.VeiculoCatalogo.ano == veiculo.ano
    ).first()

    if existente:
        raise HTTPException(
            status_code=409,
            detail="Esse modelo e ano já estão cadastrados"
        )

    novo_veiculo = models.VeiculoCatalogo(**veiculo.model_dump())

    db.add(novo_veiculo)
    db.commit()
    db.refresh(novo_veiculo)

    return novo_veiculo


@router.get("/{veiculo_id}", response_model=VeiculoCatalogoResponse)
def buscar_veiculo(
    veiculo_id: int,
    db: Session = Depends(get_db)
):
    veiculo = db.query(models.VeiculoCatalogo).filter(
        models.VeiculoCatalogo.id == veiculo_id
    ).first()

    if not veiculo:
        raise HTTPException(
            status_code=404,
            detail="Veículo não encontrado"
        )

    return veiculo


@router.delete("/{veiculo_id}", status_code=204)
def excluir_veiculo(
    veiculo_id: int,
    db: Session = Depends(get_db)
):
    veiculo = db.query(models.VeiculoCatalogo).filter(
        models.VeiculoCatalogo.id == veiculo_id
    ).first()

    if not veiculo:
        raise HTTPException(
            status_code=404,
            detail="Veículo não encontrado"
        )

    db.delete(veiculo)
    db.commit()