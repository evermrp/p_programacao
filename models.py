from sqlmodel import SQLModel, Field

class Orgao(SQLModel, table=True):
    id: int| None = Field(default=None, primary_key=True)
    nome: str = Field(..., title="Nome do Orgão")
    cnpj: str = Field(..., title="CNPJ")
    telefone: int = Field(..., title="Telefone")
    email: str = Field(...,title="E-mailInstitucional")
    endereco: str = Field(..., title="Endereço")

class Setor(SQLModel, table=True):
    id: int| None = Field(default=None, primary_key=True)
    setor_nome: str = Field(..., title="Nome do setor")
    descricao_setor: str = Field(..., title="Descrição do setor")
    orgao_id: int = Field(foreign_key="orgao.id", title="Orgão")

class Atividade(SQLModel, table=True):
    id: int| None = Field(default=None, primary_key=True)
    descricao_atividade: str = Field(..., title="Descrição")
    setor_id: int = Field(foreign_key="orgao.id", title="Orgão")

class Objetivo(SQLModel, table=True):
    id: int| None = Field(default=None, primary_key=True)
    objetivo: str = Field(..., title="Objetivos e Funções")
    atividade_id: int = Field(foreign_key="orgao.id", title="Orgão")