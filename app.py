import streamlit as st
from classes import PRODUTO, VENDA
from arquivos import (
    cadastrar_produtos,
    salvar_produtos,
    cadastrar_vendas,
    salvar_vendas
)

try:
    produtos = cadastrar_produtos()
except Exception as e:
    st.error(f"Erro ao carregar produtos: {e}")
    produtos = []

try:
    vendas = cadastrar_vendas()
except Exception as e:
    st.error(f"Erro ao carregar vendas: {e}")
    vendas = []

st.title(" Sistema de Controle de Estoque")

aba1, aba2 = st.tabs([" Cadastro de Produtos", " Registro de Vendas"])

with aba1:
    st.header("Cadastrar novo produto")
    nome = st.text_input("Nome do produto")
    preco = st.number_input("Preço (R$)", min_value=0.0, format="%.2f")
    quantidade = st.number_input("Quantidade em estoque", min_value=0, step=1)

    if st.button("Adicionar produto"):
        if nome.strip() and preco > 0 and quantidade > 0:
            novo = PRODUTO(nome.strip(), preco, quantidade)
            produtos.append(novo)
            salvar_produtos(produtos)
            st.success(" Produto cadastrado com sucesso!")
        else:
            st.warning(" Preencha todos os campos corretamente.")

    st.subheader(" Produtos cadastrados")
    if produtos:
        for p in produtos:
            st.write(f"**{p.nome}** |  R$ {p.preco:.2f} |  Estoque: {p.quantidade}")
    else:
        st.info("Nenhum produto cadastrado ainda.")


with aba2:
    st.header("Registrar venda")
    if produtos:
        nomes_produtos = [p.nome for p in produtos]
        escolhido = st.selectbox("Escolha o produto", nomes_produtos)
        qtd_venda = st.number_input("Quantidade", min_value=1, step=1)

        if st.button("Registrar venda"):
            produto = next((p for p in produtos if p.nome == escolhido), None)
            if produto and qtd_venda <= produto.quantidade:
                nova_venda = VENDA(produto, qtd_venda)
                vendas.append(nova_venda)
                produto.quantidade -= qtd_venda

                salvar_produtos(produtos)
                salvar_vendas(vendas)

                st.success(f" Venda registrada: {qtd_venda}x {produto.nome}")
            else:
                st.error(" Quantidade maior que o estoque disponível.")
    else:
        st.warning(" Nenhum produto disponível para venda.")

    st.subheader(" Histórico de Vendas")
    if vendas:
        for v in vendas:
            st.write(f"🗓 {v.data} | {v.quantidade}x {v.produto.nome} |  Total: R$ {v.valor_total:.2f}")
    else:
        st.info("Nenhuma venda registrada ainda.")
