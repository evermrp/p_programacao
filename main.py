from fastapi import FastAPI, Request, Query, Form from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import staticFiles
from fastapi.templating import Jinja2Templates
from models import clinica
from database import criarBancoTabelas, SessionDep
from contextlib import asynccontextmanager
from typing import Annotated
from sqlmodel import Session, select


@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_tabelas()
    yield


app = FastAPI(lifespan=lifespan)
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request, Session: Annotated[Session, SessionDep], inicio:0, limite: Annotated[int,Query(le=100)] = 100), limite: int = Query(10, ge=1)):
    orgaos = session.exec(select(Orgao)).all()
    return templates.TemplateResponse("index.html", {"request": request, "orgaos": orgaos})


@app.post("/orgaos", response_model=Orgao)
def criar_orgao(orgao: Orgao, session: Session = Depends(get_session)):
    session.add(orgao)
    session.commit()
    session.refresh(orgao)
    return orgao


@app.get("/orgaos", response_model=list[Orgao])
def listar_orgaos(session: Session = Depends(get_session)):
    return session.exec(select(Orgao)).all()



@app.post("/setores", response_model=Setor)
def criar_setor(setor: Setor, session: Session = Depends(get_session)):
    session.add(setor)
    session.commit()
    session.refresh(setor)
    return setor


@app.get("/setores", response_model=list[Setor])
def listar_setores(session: Session = Depends(get_session)):
    return session.exec(select(Setor)).all()


@app.post("/atividades", response_model=Atividade)
def criar_atividade(atividade: Atividade, session: Session = Depends(get_session)):
    session.add(atividade)
    session.commit()
    session.refresh(atividade)
    return atividade


@app.get("/atividades", response_model=list[Atividade])
def listar_atividades(session: Session = Depends(get_session)):
    return session.exec(select(Atividade)).all()


@app.post("/objetivos", response_model=Objetivo)
def criar_objetivo(objetivo: Objetivo, session: Session = Depends(get_session)):
    session.add(objetivo)
    session.commit()
    session.refresh(objetivo)
    return objetivo


@app.get("/objetivos", response_model=list[Objetivo])
def listar_objetivos(session: Session = Depends(get_session)):
    return session.exec(select(Objetivo)).all()