from datetime import datetime

class PRODUTO:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def __str__(self):
        return f"{self.nome};{self.preco};{self.quantidade}"


def carregar_produto(linha):
    nome, preco, quantidade = linha.split(";")
    return PRODUTO(nome, float(preco), int(quantidade))


class VENDA:
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade
        self.data = datetime.now().strftime("%d/%m/%Y %H:%M")
        self.valor_total = produto.preco * quantidade

    def __str__(self):
        return f"{self.data};{self.produto.nome};{self.quantidade};{self.valor_total}"


def carregar_venda(linha):
    data, nome, quantidade, valor_total = linha.split(";")
    produto_fake = PRODUTO(nome, 0.0, 0)  # Preço e estoque não importam no histórico
    venda = VENDA(produto_fake, int(quantidade))
    venda.data = data
    venda.valor_total = float(valor_total)
    return venda
