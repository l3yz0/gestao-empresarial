"""Cria formulários para a aplicação."""

from typing import Annotated
from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse

app = FastAPI()

@app.post("/cliente/")
async def cliente(request: Request):
    token = request.cookies.get("session")
    if token:
        return RedirectResponse(url="/cliente/cadastro/")
    return RedirectResponse(url="/cliente/login/") 

@app.post("/cliente/cadastro/")
async def cadastro(
    nome: Annotated[str, Form()],
    email: Annotated[str, Form()],
    password: Annotated[str, Form()],
):
    if not nome or not email or not password:
        return {"error": "Todos os campos são obrigatórios."}

@app.post("/cliente/login/")
async def login(
    username: Annotated[str, Form()],
    password: Annotated[str, Form()],
):
    return {"username": username}

@app.post("/cliente/dados/")
async def dados(
    nome: Annotated[str, Form()],
    idade: Annotated[int, Form()],
):
    return {"Nome": nome, "Idade": idade}

@app.post("/fornecedores/")
async def fornecedores(request: Request):
    token = request.cookies.get("session")
    if token:
        return RedirectResponse(url="/fornecedores/cadastro/")
    return RedirectResponse(url="/fornecedores/login/")

@app.post("/fornecedores/cadastro/")
async def cadastro(
    nome: Annotated[str, Form()],
    email: Annotated[str, Form()],
    password: Annotated[str, Form()],
):
    if not nome or not email or not password:
        return {"error": "Todos os campos são obrigatórios."}

@app.post("/fornecedores/login/")
async def login(
    username: Annotated[str, Form()],
    password: Annotated[str, Form()],
):
    return {"username": username}

@app.post("/fornecedores/dados/")
async def dados(
    nomeEmpresa: Annotated[str, Form()],
    produto: Annotated[str, Form()],
):
    return {"Empresa": nomeEmpresa, "Produto": produto}