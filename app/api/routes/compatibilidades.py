from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db import models
from app.schemas.compatibilidade import CompatibilidadeCreate

router = APIRouter(
    prefix="/compatibilidades",
    tags=["Compatibilidade de Peças"]
)


@router.post("/", status_code=201)
def criar_compatibilidade(
    dados: CompatibilidadeCreate,
    db: Session = Depends(get_db)
):
    peca = db.query(models.Peca).filter(
        models.Peca.id == dados.peca_id
    ).first()

    if not peca:
        raise HTTPException(
            status_code=404,
            detail="Peça não encontrada"
        )

    veiculo = db.query(models.VeiculoCatalogo).filter(
        models.VeiculoCatalogo.id == dados.veiculo_catalogo_id
    ).first()

    if not veiculo:
        raise HTTPException(
            status_code=404,
            detail="Veículo não encontrado"
        )

    if veiculo in peca.veiculos:
        raise HTTPException(
            status_code=409,
            detail="Essa compatibilidade já está cadastrada"
        )

    peca.veiculos.append(veiculo)
    db.commit()

    return {
        "mensagem": "Compatibilidade cadastrada com sucesso!",
        "peca": peca.nome,
        "veiculo": veiculo.modelo,
        "ano": veiculo.ano
    }


@router.get("/peca/{peca_id}")
def listar_veiculos_compativeis(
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

    return [
        {
            "id": veiculo.id,
            "marca": veiculo.marca,
            "modelo": veiculo.modelo,
            "ano": veiculo.ano
        }
        for veiculo in peca.veiculos
    ]