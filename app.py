import streamlit as st
from classes import PRODUTO, VENDA, Cliente
from arquivos import (
    cadastrar_produtos,
    salvar_produtos,
    cadastrar_vendas,
    salvar_vendas,
    carregar_clientes,
    salvar_clientes
)

try:
    produtos = cadastrar_produtos()
except:
    produtos = []

try:
    vendas = cadastrar_vendas()
except:
    vendas = []

try:
    clientes = carregar_clientes()
except:
    clientes = []


st.title("Sistema de Controle de Estoque")

aba1, aba2, aba3 = st.tabs(["Cadastro de Produtos", "Registro de Vendas", "Cadastro de Clientes"])

with aba1:
    st.header("Cadastrar produto")
    nome = st.text_input("Nome do produto")
    preco = st.number_input("Preço", min_value=0.0, format="%.2f")
    quantidade = st.number_input("Quantidade", min_value=0, step=1)

    if st.button("Salvar produto"):
        if nome and preco > 0 and quantidade > 0:
            novo = PRODUTO(nome, preco, quantidade)
            produtos.append(novo)
            salvar_produtos(produtos)
            st.success("Produto salvo")
        else:
            st.warning("Preencha tudo certinho")

    st.subheader("Lista de produtos")
    if produtos:
        for p in produtos:
            st.write(f"{p.nome} - R$ {p.preco:.2f} - Estoque: {p.quantidade}")
    else:
        st.write("Nenhum produto cadastrado")

with aba2:
    st.header("Registrar venda")
    if produtos and clientes:
        nomes_produtos = [p.nome for p in produtos]
        nomes_clientes = [c.nome for c in clientes]

        escolhido_produto = st.selectbox("Produto", nomes_produtos)
        escolhido_cliente = st.selectbox("Cliente", nomes_clientes)
        qtd_venda = st.number_input("Quantidade", min_value=1, step=1)

        if st.button("Salvar venda"):
            produto = next((p for p in produtos if p.nome == escolhido_produto), None)
            cliente = next((c for c in clientes if c.nome == escolhido_cliente), None)

            if produto and cliente and qtd_venda <= produto.quantidade:
                nova_venda = VENDA(produto, qtd_venda, cliente)
                vendas.append(nova_venda)
                produto.quantidade -= qtd_venda

                salvar_produtos(produtos)
                salvar_vendas(vendas)

                st.success(f"Venda feita: {qtd_venda}x {produto.nome} para {cliente.nome}")
            else:
                st.error("Quantidade maior que estoque")
    else:
        st.warning("Cadastre produtos e clientes antes de vender")

    st.subheader("Histórico de vendas")
    if vendas:
        for v in vendas:
            st.write(f"{v.data} - {v.quantidade}x {v.produto.nome} - Cliente: {v.cliente.nome} - Total: R$ {v.valor_total:.2f}")
    else:
        st.write("Nenhuma venda registrada")

with aba3:
    st.header("Cadastrar cliente")
    cpf = st.text_input("CPF")
    nome = st.text_input("Nome completo")
    nascimento = st.text_input("Data de nascimento")
    cep = st.text_input("CEP")
    telefone = st.text_input("Telefone")

    if st.button("Salvar cliente"):
        if cpf and nome and nascimento and cep and telefone:
            novo = Cliente(cpf, nome, nascimento, cep, telefone)
            clientes.append(novo)
            salvar_clientes(clientes)
            st.success("Cliente salvo")
        else:
            st.warning("Preencha tudo certinho")

    st.subheader("Lista de clientes")
    if clientes:
        for c in clientes:
            st.write(f"{c.nome} - CPF: {c.cpf} - Tel: {c.telefone}")
    else:
        st.write("Nenhum cliente cadastrado")
