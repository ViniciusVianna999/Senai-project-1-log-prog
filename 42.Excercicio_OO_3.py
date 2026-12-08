# Crie uma classe chamada Reservatorio que controle o nível de 
# fluido de forma estritamente segura.


# i. O construtor deve receber a identificacao (ex: "Tanque-A"), 
# a capacidade_maxima em litros e 
# o nivel_inicial (padrão zero).

class Reservatorio:

    def __init__(self, identificacao, capacidade_maxima,
                 nivel_inicial=0):
        self.identificacao = identificacao
        self._capacidade_maxima = capacidade_maxima
        # ii. O atributo capacidade_maxima deve ser protegido e 
        # acessível apenas para leitura via @property 
        # (não deve ser alterado após a construção).

        self._nivel_inicial = nivel_inicial
        self._nivel_atual = nivel_inicial
   
        # iii. O atributo nivel_atual deve ser protegido (_nivel_atual) 
        # e possuir @property e @nivel_atual.setter. 
        # O setter deve garantir que o volume nunca fique 
        # abaixo de zero e nunca ultrapasse a capacidade_maxima.

    def get_nivel_inicial(self):
        return self._nivel_inicial

    # property para o capacidade_maxima
    @property
    def capacidade_maxima(self):
        return self._capacidade_maxima

    # Sobre Nivel_Atual
    @property
    def nivel_atual(self):
        return self._nivel_atual

    @nivel_atual.setter
    def nivel_atual(self, novo_nivel):
        # nunca fique abaixo de zero e 
        # nunca ultrapasse a capacidade_maxima
        if novo_nivel < 0 or novo_nivel > self.capacidade_maxima:
            print(f'O novo nível não pode ser negativo.\
                  \nE nem pode ser maior do que a capacidade máxima.')
        else:
            self._nivel_atual = novo_nivel
            # tem que ser com _

    # iv. Crie uma propriedade somente-leitura chamada porcentagem_ocupada que 
    # retorne o percentual atual de preenchimento do tanque (de 0 a 100%).
    @property
    def porcentagem_ocupada(self):
        porcentagem = (self.nivel_atual/self.capacidade_maxima)*100
        return porcentagem

    # v. Crie uma propriedade booleana alerta_nivel_baixo que retorne True 
    # se a ocupação estiver abaixo de 20%, e False caso contrário.
    @property
    def alerta_nivel_baixo(self):
        if self.porcentagem_ocupada < 20:
            return True

        return False

    # vi. Implemente os métodos abastecer(litros) e consumir(litros) 
    # retornando True se a operação for concluída com sucesso ou False se 
    # a operação for rejeitada por limites físicos.
    def abastecer(self, litros):
        novo_nivel = self.nivel_atual + litros
        if novo_nivel > self.capacidade_maxima:
            return False

        self.nivel_atual = novo_nivel
        return True

    def consumir(self, litros):
        novo_nivel = self.nivel_atual - litros
        if novo_nivel < 0:
            return False
        
        self.nivel_atual = novo_nivel
        return True


p1 = Reservatorio('Maquina 1', 40, 20)
print(f'Inicio: {p1.nivel_atual}') # isso é o get_nivel_atual() // .property
# p1.get_nivel_atual() -> se fosse com get
p1.nivel_atual = 25 # isso é o set_nivel_atual(25)
print(f'Depois da atualização: {p1.nivel_atual}')
# p1.set_nivel_atual(25) -> se fosse com set
p1.abastecer(5)
print(f'Depois de abastecer: {p1.nivel_atual}')

p1.consumir(10)
print(f'Depois de consumir: {p1.nivel_atual}')