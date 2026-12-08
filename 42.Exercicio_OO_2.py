# Desenvolva uma classe chamada Produto que aplique encapsulamento para 
# proteger essas regras de negócio.

# i. A classe deve inicializar com nome, preco e quantidade (padrão zero).
# ii. O atributo preco deve ser protegido (_preco) e controlado via 
# @property e @preco.setter. O setter não deve aceitar valores menores ou 
# iguais a zero.
# iii. O atributo quantidade deve ser protegido (_quantidade) e 
# controlado via @property e @quantidade.setter. 
# O setter não deve aceitar valores negativos.
# iv. O construtor __init__ deve obrigatoriamente acionar as propriedades 
# (sem underline) para que os dados já nasçam validados na criação do objeto.

class Produto:

    def __init__(self, nome, preco, quantidade=0):
        self.preco = preco # esse cara valida o valor passado
        self._preco = preco # esse guarda o valor validado

        self.qtd = quantidade # esse cara valida a qtd passado
        self._quantidade = quantidade # esse guarda a qtd validada

        self.nome = nome

    @property
    def preco(self):
        return self._preco # é onde esta guardado

    @preco.setter
    def preco(self, novo_preco):
        if novo_preco > 0:
            self._preco = novo_preco
        else:
            raise ValueError

    # mesma coisa para Quantidade

    @property
    def qtd(self):
        return self._quantidade

    @qtd.setter
    def qtd(self, nova_quantidade):
        if nova_quantidade >= 0:
            self._quantidade = nova_quantidade
        else:
            raise ValueError

    # v. Implemente a propriedade somente-leitura valor_total_estoque 
    # (apenas @property, sem setter), que calcula e retorna dinamicamente 
    # preco * quantidade.

    @property
    def valor_total_estoque(self):
        return self.preco * self.qtd

    # se for uma propriedade
        # maizena.qtd
    # se for um get
        # maizena.get_qtd()

    # Crie os métodos adicionar_estoque(qtd) e remover_estoque(qtd). 
    # O método de remoção deve validar se há saldo suficiente antes de subtrair, 
    # retornando um booleano de confirmação.

    def adicionar_estoque(self, nova_quantidade):
        if nova_quantidade <= 0:
            print('Insira valores positivos para adicionar')
            return False

        self._quantidade += nova_quantidade # usando a variavel
        # self.qtd = self.qtd + nova_quantidade # usando o property e setter
        return True

    def remover_estoque(self, quantidade):
        if quantidade <= 0:
            print('Insira valores positivos para remover')
            return False

        self._quantidade -= quantidade
        return True