
from typing import Optional

from sqlmodel import Field, Relationship, SQLModel



class Orgao(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nome: str = Field(title="Nome do Órgão")
    cnpj: str = Field(title="CNPJ")
    telefone: str = Field(title="Telefone")  # str para aceitar DDD, parênteses e traço
    email: str = Field(title="E-mail institucional")
    endereco: str = Field(title="Endereço")

    # Um órgão possui vários setores
    setores: list["Setor"] = Relationship(back_populates="orgao")


class Setor(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    setor_nome: str = Field(title="Nome do setor")
    descricao_setor: str = Field(title="Descrição do setor")
    orgao_id: int = Field(foreign_key="orgao.id", title="Órgão")  # FK -> Orgao

    orgao: Optional[Orgao] = Relationship(back_populates="setores")
    atividades: list["Atividade"] = Relationship(back_populates="setor")
    responsaveis: list["Responsavel"] = Relationship(back_populates="setor")



class Atividade(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    descricao_atividade: str = Field(title="Descrição da atividade")
    setor_id: int = Field(foreign_key="setor.id", title="Setor")  # FK -> Setor

    setor: Optional[Setor] = Relationship(back_populates="atividades")
    objetivos: list["Objetivo"] = Relationship(back_populates="atividade")



class Objetivo(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    objetivo: str = Field(title="Objetivos e Funções")
    atividade_id: int = Field(foreign_key="atividade.id", title="Atividade")  # FK -> Atividade

    atividade: Optional[Atividade] = Relationship(back_populates="objetivos")
    indicadores: list["Indicador"] = Relationship(back_populates="objetivo")


class Responsavel(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nome: str = Field(title="Nome do responsável")
    cargo: str = Field(title="Cargo")
    email: str = Field(title="E-mail do responsável")
    setor_id: int = Field(foreign_key="setor.id", title="Setor")  # FK -> Setor

    setor: Optional[Setor] = Relationship(back_populates="responsaveis")



class Indicador(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nome: str = Field(title="Nome do indicador")
    meta: str = Field(title="Meta a atingir")
    unidade: str = Field(title="Unidade de medida")
    objetivo_id: int = Field(foreign_key="objetivo.id", title="Objetivo")  # FK -> Objetivo

    objetivo: Optional[Objetivo] = Relationship(back_populates="indicadores")
