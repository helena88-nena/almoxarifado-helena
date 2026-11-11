class Almoxarifado:
    def __init__(self, unidade):
        self.unidade = unidade
        self.produtos = []
    def adicionar(self, produto):
        self.produtos.append(produto)
    def contar_em_falta(self):
        total = 0
        for p in self.produtos:
            if p.situacao() == "em falta":
                total == total + 1
        return total
    def listar_produtos(self):
        lista = []
        for p in self.produtos:
            lista.append(p.listar_produtos())
        return lista
    def listar_estoque(self):
        return self.produtos
    def situacao(self):
        if self.quantidade == 0:
            return "Em falta"
        elif self.quantidade <= 4:
            return "Repor"
        else:
            return "OK"
    def listar_produtos(self):
        return {
            "codigo": self.codigo,
            "nome": self.nome,
            "quantidade": self.quantidade,
            "preco": self.preco,
            "situacao": self.situacao()
        }
    def entrada(self, qtd):
        self.quantidade = self.quantidade + qtd
    def saida(self, qtd):
        if qtd <= self.quantidade:
            self.quantidade = self.quantidade - qtd
            return True
        return False
