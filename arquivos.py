import os
from classes import PRODUTO, VENDA, Cliente, carregar_produto, carregar_venda

def cadastrar_produtos():
    lista_produtos = []
    if os.path.exists("produtos.txt"):
        with open("produtos.txt", "r", encoding="utf-8", errors="ignore") as f:
            for linha in f:
                lista_produtos.append(carregar_produto(linha.strip()))
    return lista_produtos

def salvar_produtos(produtos):
    with open("produtos.txt", "w", encoding="utf-8") as f:
        for p in produtos:
            f.write(str(p) + "\n")

def cadastrar_vendas():
    lista_vendas = []
    if os.path.exists("vendas.txt"):
        with open("vendas.txt", "r", encoding="utf-8", errors="ignore") as f:
            for linha in f:
                lista_vendas.append(carregar_venda(linha.strip()))
    return lista_vendas

def salvar_vendas(vendas):
    with open("vendas.txt", "w", encoding="utf-8") as f:
        for v in vendas:
            f.write(str(v) + "\n")


def carregar_clientes():
    clientes = []
    if os.path.exists("clientes.txt"):
        with open("clientes.txt", "r", encoding="utf-8", errors="ignore") as f:
            for linha in f:
                clientes.append(Cliente.from_string(linha))
    return clientes

def salvar_clientes(clientes):
    with open("clientes.txt", "w", encoding="utf-8") as f:
        for c in clientes:
            f.write(c.to_string() + "\n")