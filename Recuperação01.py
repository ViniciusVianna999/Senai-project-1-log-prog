# Uma rede de cinemas precisa modernizar o controle de bilheteria das suas salas de exibição. Foi solicitada
# a criação da classe SessaoCinema utilizando os conceitos fundamentais de Orientação a Objetos em Python,
# sem herança, para gerenciar vendas, cancelamentos e capacidade máxima de lugares.

class SessaoCinema:
   
    def __init__(self, filme, sala, capacidade=0, ingressos_vendidos= 0, aberta=True):
        self.filme = filme
        self.sala = sala
        self.capacidade = capacidade
        self.ingressos_vendidos = ingressos_vendidos
        self.aberta = aberta

    def vender_ingresso(self, quantidade):
        if quantidade > 0 and self.ingressos_vendidos + quantidade <= self.capacidade:
            self.ingressos_vendidos += quantidade
            return True
        else:
            print('Vagas insuficientes')

    def cancelar_ingressos(self, quantidade):
        if quantidade > 0 and quantidade <= self.ingressos_vendidos:
            self.ingressos_vendidos -= quantidade
            return True
        else:
            print('Erro: Não foi possivel cancelar o pedido"')

    def encerrar_vendas(self):
        self.aberta = False
        print('vendas encerradas')

    def exibir_painel(self):
        print(f'{self.filme}')
        print(f'{self.sala}')
        print(f'{self.capacidade}')
        print(f'{self.ingressos_vendidos/self.capacidade}')
        print(f'Vagas disponiveis:{self.aberta}')

sessao1 = SessaoCinema('Vingadores', 'sala 2', 20, 13)
sessao2 = SessaoCinema('SHREK', 'sala 3', 30, 10)
sessao1.exibir_painel()
sessao2.exibir_painel()
