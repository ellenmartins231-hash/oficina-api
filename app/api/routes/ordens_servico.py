from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db import models
from app.schemas.ordem_servico import (
    OrdemServicoCreate,
    OrdemServicoUpdate,
    OrdemServicoResponse
)

router = APIRouter(prefix="/ordens-servico", tags=["Ordens de Serviço"])


@router.get("/", response_model=list[OrdemServicoResponse])
def listar_ordens(
    status: str | None = None,
    veiculo_id: int | None = None,
    pagina: int = Query(1, ge=1),
    limite: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    consulta = db.query(models.OrdemServico)

    if status:
        consulta = consulta.filter(models.OrdemServico.status == status)

    if veiculo_id:
        consulta = consulta.filter(
            models.OrdemServico.veiculo_id == veiculo_id
        )

    ordens = (
        consulta
        .order_by(models.OrdemServico.data_abertura.desc())
        .offset((pagina - 1) * limite)
        .limit(limite)
        .all()
    )

    return ordens


@router.post("/", response_model=OrdemServicoResponse, status_code=201)
def criar_ordem(dados: OrdemServicoCreate, db: Session = Depends(get_db)):
    veiculo = db.query(models.Veiculo).filter(
        models.Veiculo.id == dados.veiculo_id
    ).first()

    if not veiculo:
        raise HTTPException(status_code=404, detail="Veículo não encontrado")

    ordem_aberta = db.query(models.OrdemServico).filter(
        models.OrdemServico.veiculo_id == dados.veiculo_id,
        models.OrdemServico.status == "aberta"
    ).first()

    if ordem_aberta:
        raise HTTPException(
            status_code=409,
            detail="Este veículo já possui uma ordem de serviço aberta"
        )

    nova_ordem = models.OrdemServico(**dados.model_dump())

    db.add(nova_ordem)
    db.commit()
    db.refresh(nova_ordem)

    return nova_ordem


@router.get("/{ordem_id}", response_model=OrdemServicoResponse)
def buscar_ordem(ordem_id: int, db: Session = Depends(get_db)):
    ordem = db.query(models.OrdemServico).filter(
        models.OrdemServico.id == ordem_id
    ).first()

    if not ordem:
        raise HTTPException(
            status_code=404,
            detail="Ordem de serviço não encontrada"
        )

    return ordem


@router.put("/{ordem_id}", response_model=OrdemServicoResponse)
def atualizar_ordem(
    ordem_id: int,
    dados: OrdemServicoUpdate,
    db: Session = Depends(get_db)
):
    ordem = db.query(models.OrdemServico).filter(
        models.OrdemServico.id == ordem_id
    ).first()

    if not ordem:
        raise HTTPException(
            status_code=404,
            detail="Ordem de serviço não encontrada"
        )

    veiculo = db.query(models.Veiculo).filter(
        models.Veiculo.id == dados.veiculo_id
    ).first()

    if not veiculo:
        raise HTTPException(status_code=404, detail="Veículo não encontrado")

    if dados.status == "aberta":
        outra_ordem = db.query(models.OrdemServico).filter(
            models.OrdemServico.veiculo_id == dados.veiculo_id,
            models.OrdemServico.status == "aberta",
            models.OrdemServico.id != ordem_id
        ).first()

        if outra_ordem:
            raise HTTPException(
                status_code=409,
                detail="Este veículo já possui outra ordem de serviço aberta"
            )

    for campo, valor in dados.model_dump().items():
        setattr(ordem, campo, valor)

    db.commit()
    db.refresh(ordem)

    return ordem


@router.delete("/{ordem_id}", status_code=204)
def excluir_ordem(ordem_id: int, db: Session = Depends(get_db)):
    ordem = db.query(models.OrdemServico).filter(
        models.OrdemServico.id == ordem_id
    ).first()

    if not ordem:
        raise HTTPException(
            status_code=404,
            detail="Ordem de serviço não encontrada"
        )

    db.delete(ordem)
    db.commit()