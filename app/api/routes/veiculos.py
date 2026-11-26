from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db import models
from app.schemas.veiculo import VeiculoCreate, VeiculoResponse

router = APIRouter(prefix="/veiculos", tags=["Veículos"])


@router.get("/", response_model=list[VeiculoResponse])
def listar_veiculos(
    marca: str | None = None,
    modelo: str | None = None,
    placa: str | None = None,
    pagina: int = Query(1, ge=1),
    limite: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    consulta = db.query(models.Veiculo)

    if marca:
        consulta = consulta.filter(models.Veiculo.marca.ilike(f"%{marca}%"))

    if modelo:
        consulta = consulta.filter(models.Veiculo.modelo.ilike(f"%{modelo}%"))

    if placa:
        consulta = consulta.filter(models.Veiculo.placa.ilike(f"%{placa}%"))

    veiculos = (
        consulta
        .order_by(models.Veiculo.modelo)
        .offset((pagina - 1) * limite)
        .limit(limite)
        .all()
    )

    return veiculos


@router.post("/", response_model=VeiculoResponse, status_code=201)
def criar_veiculo(veiculo: VeiculoCreate, db: Session = Depends(get_db)):
    cliente = db.query(models.Cliente).filter(
        models.Cliente.id == veiculo.cliente_id
    ).first()

    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    placa_existente = db.query(models.Veiculo).filter(
        models.Veiculo.placa == veiculo.placa
    ).first()

    if placa_existente:
        raise HTTPException(status_code=409, detail="Placa já cadastrada")

    novo_veiculo = models.Veiculo(**veiculo.model_dump())

    db.add(novo_veiculo)
    db.commit()
    db.refresh(novo_veiculo)

    return novo_veiculo


@router.get("/{veiculo_id}", response_model=VeiculoResponse)
def buscar_veiculo(veiculo_id: int, db: Session = Depends(get_db)):
    veiculo = db.query(models.Veiculo).filter(
        models.Veiculo.id == veiculo_id
    ).first()

    if not veiculo:
        raise HTTPException(status_code=404, detail="Veículo não encontrado")

    return veiculo


@router.put("/{veiculo_id}", response_model=VeiculoResponse)
def atualizar_veiculo(
    veiculo_id: int,
    dados: VeiculoCreate,
    db: Session = Depends(get_db)
):
    veiculo = db.query(models.Veiculo).filter(
        models.Veiculo.id == veiculo_id
    ).first()

    if not veiculo:
        raise HTTPException(status_code=404, detail="Veículo não encontrado")

    cliente = db.query(models.Cliente).filter(
        models.Cliente.id == dados.cliente_id
    ).first()

    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    placa_existente = db.query(models.Veiculo).filter(
        models.Veiculo.placa == dados.placa,
        models.Veiculo.id != veiculo_id
    ).first()

    if placa_existente:
        raise HTTPException(status_code=409, detail="Placa já cadastrada")

    for campo, valor in dados.model_dump().items():
        setattr(veiculo, campo, valor)

    db.commit()
    db.refresh(veiculo)

    return veiculo


@router.delete("/{veiculo_id}", status_code=204)
def excluir_veiculo(veiculo_id: int, db: Session = Depends(get_db)):
    veiculo = db.query(models.Veiculo).filter(
        models.Veiculo.id == veiculo_id
    ).first()

    if not veiculo:
        raise HTTPException(status_code=404, detail="Veículo não encontrado")

    db.delete(veiculo)
    db.commit()