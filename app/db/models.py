from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    Float,
    DateTime,
    Boolean,
    Table
)
from sqlalchemy.orm import relationship
from datetime import datetime

from app.db.database import Base


# RELACIONAMENTO ENTRE PEÇAS E VEÍCULOS DO CATÁLOGO
compatibilidades_pecas = Table(
    "compatibilidades_pecas",
    Base.metadata,
    Column("peca_id", Integer, ForeignKey("pecas.id"), primary_key=True),
    Column(
        "veiculo_catalogo_id",
        Integer,
        ForeignKey("veiculos_catalogo.id"),
        primary_key=True
    )
)


class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    telefone = Column(String(20), nullable=False)
    cpf = Column(String(14), unique=True, nullable=False)

    veiculos = relationship("Veiculo", back_populates="cliente")


class Veiculo(Base):
    __tablename__ = "veiculos"

    id = Column(Integer, primary_key=True, index=True)
    marca = Column(String(50), nullable=False)
    modelo = Column(String(50), nullable=False)
    ano = Column(Integer, nullable=False)
    placa = Column(String(10), unique=True, nullable=False)

    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)

    cliente = relationship("Cliente", back_populates="veiculos")
    ordens_servico = relationship("OrdemServico", back_populates="veiculo")


class OrdemServico(Base):
    __tablename__ = "ordens_servico"

    id = Column(Integer, primary_key=True, index=True)
    descricao = Column(String(255), nullable=False)
    valor = Column(Float, nullable=False)
    status = Column(String(20), default="aberta", nullable=False)
    data_abertura = Column(DateTime, default=datetime.utcnow)

    veiculo_id = Column(Integer, ForeignKey("veiculos.id"), nullable=False)

    veiculo = relationship("Veiculo", back_populates="ordens_servico")


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    senha_hash = Column(String(255), nullable=False)


class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(120), nullable=False)
    descricao = Column(String(500), nullable=False)
    categoria = Column(String(80), nullable=False)
    imagem = Column(String(255), nullable=True)
    ativo = Column(Boolean, default=True, nullable=False)


# VEÍCULOS DISPONÍVEIS NO CATÁLOGO
class VeiculoCatalogo(Base):
    __tablename__ = "veiculos_catalogo"

    id = Column(Integer, primary_key=True, index=True)
    marca = Column(String(50), nullable=False, default="Chevrolet")
    modelo = Column(String(50), nullable=False)
    ano = Column(Integer, nullable=False)

    pecas = relationship(
        "Peca",
        secondary=compatibilidades_pecas,
        back_populates="veiculos"
    )


# PEÇAS DO CATÁLOGO
class Peca(Base):
    __tablename__ = "pecas"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(120), nullable=False)
    descricao = Column(String(500), nullable=False)
    categoria = Column(String(80), nullable=False)
    imagem = Column(String(255), nullable=True)
    ativo = Column(Boolean, default=True, nullable=False)

    veiculos = relationship(
        "VeiculoCatalogo",
        secondary=compatibilidades_pecas,
        back_populates="pecas"
    )

class Feedback(Base):
    __tablename__ = "feedbacks"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    nota = Column(Integer, nullable=False)
    comentario = Column(String(500), nullable=False)
    data_criacao = Column(DateTime, default=datetime.utcnow)
