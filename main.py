
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import select

from database import SessionDep, criarBancoTabelas
from models import Atividade, Indicador, Objetivo, Orgao, Responsavel, Setor


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Executa ao ligar o servidor: cria as tabelas do banco, se necessário."""
    criarBancoTabelas()
    yield


app = FastAPI(lifespan=lifespan)
templates = Jinja2Templates(directory="templates")


def voltar_para_home():
    """303 See Other: faz o navegador buscar "/" com GET após o POST."""
    return RedirectResponse(url="/", status_code=303)



@app.get("/", response_class=HTMLResponse)
def home(request: Request, sessao: SessionDep):
    """Busca todas as listas e as envia ao template (selects e tabelas)."""
    contexto = {
        "orgaos": sessao.exec(select(Orgao)).all(),
        "setores": sessao.exec(select(Setor)).all(),
        "atividades": sessao.exec(select(Atividade)).all(),
        "objetivos": sessao.exec(select(Objetivo)).all(),
        "responsaveis": sessao.exec(select(Responsavel)).all(),
        "indicadores": sessao.exec(select(Indicador)).all(),
    }
    return templates.TemplateResponse(request, "home.html", contexto)

@app.post("/orgaos")
def criar_orgao(
    sessao: SessionDep,
    nome: Annotated[str, Form()],
    cnpj: Annotated[str, Form()],
    telefone: Annotated[str, Form()],
    email: Annotated[str, Form()],
    endereco: Annotated[str, Form()],
):
    sessao.add(Orgao(nome=nome, cnpj=cnpj, telefone=telefone, email=email, endereco=endereco))
    sessao.commit()
@app.post("/setores")
def criar_setor(
    return voltar_para_home()
    sessao: SessionDep,
    orgao_id: Annotated[int, Form()],
    setor_nome: Annotated[str, Form()],
    descricao_setor: Annotated[str, Form()],
):
    sessao.add(Setor(orgao_id=orgao_id, setor_nome=setor_nome, descricao_setor=descricao_setor))
    sessao.commit()
    return voltar_para_home()



@app.post("/responsaveis")
def criar_responsavel(
    sessao: SessionDep,
    setor_id: Annotated[int, Form()],
    nome: Annotated[str, Form()],
    cargo: Annotated[str, Form()],
    email: Annotated[str, Form()],
):
    sessao.add(Responsavel(setor_id=setor_id, nome=nome, cargo=cargo, email=email))
    sessao.commit()
    return voltar_para_home()



@app.post("/atividades")
def criar_atividade(
    sessao: SessionDep,
    setor_id: Annotated[int, Form()],
    descricao_atividade: Annotated[str, Form()],
):
    sessao.add(Atividade(setor_id=setor_id, descricao_atividade=descricao_atividade))
    sessao.commit()
    return voltar_para_home()



@app.post("/objetivos")
def criar_objetivo(
    sessao: SessionDep,
    atividade_id: Annotated[int, Form()],
    objetivo: Annotated[str, Form()],
):
    sessao.add(Objetivo(atividade_id=atividade_id, objetivo=objetivo))
    sessao.commit()
    return voltar_para_home()



@app.post("/indicadores")
def criar_indicador(
    sessao: SessionDep,
    objetivo_id: Annotated[int, Form()],
    nome: Annotated[str, Form()],
    meta: Annotated[str, Form()],
    unidade: Annotated[str, Form()],
):
    sessao.add(Indicador(objetivo_id=objetivo_id, nome=nome, meta=meta, unidade=unidade))
    sessao.commit()
    return voltar_para_home()
