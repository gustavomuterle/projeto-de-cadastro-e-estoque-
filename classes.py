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
    def __init__(self, produto, quantidade, cliente):
        self.produto = produto
        self.quantidade = quantidade
        self.cliente = cliente
        self.data = datetime.now().strftime("%d/%m/%Y %H:%M")
        self.valor_total = produto.preco * quantidade

    def __str__(self):
        return f"{self.data};{self.produto.nome};{self.quantidade};{self.valor_total};{self.cliente.nome}"

def carregar_venda(linha):
    data, nome, quantidade, valor_total, cliente_nome = linha.split(";")
    produto_fake = PRODUTO(nome, 0.0, 0)
    cliente_fake = Cliente("00000000000", cliente_nome, "", "", "")  # só pra exibir
    venda = VENDA(produto_fake, int(quantidade), cliente_fake)
    venda.data = data
    venda.valor_total = float(valor_total)
    return venda



class Cliente:
    def __init__(self, cpf, nome, data_nasc, endereco, telefone):
        self.cpf = cpf
        self.nome = nome
        self.data_nasc = data_nasc
        self.endereco = endereco
        self.telefone = telefone

    def to_string(self):
        return f"{self.cpf};{self.nome};{self.data_nasc};{self.endereco};{self.telefone}"

    @staticmethod
    def from_string(texto):
        cpf, nome, data_nasc, endereco, telefone = texto.strip().split(";")
        return Cliente(cpf, nome, data_nasc, endereco, telefone)

