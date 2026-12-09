# Uma plataforma de e-commerce solicitou a implementação da classe ProdutoCatalogo para gerenciar
# preços, descontos promocionais e estoque de mercadorias com segurança. Para impedir dados
# inconsistentes (como nome vazio, preço negativo ou desconto abusivo), é obrigatório aplicar
# encapsulamento com atributos protegidos/privados (_ ou __) e acesso controlado por meio de getters e
# setters (utilizando métodos get_/set_ ou os decoradores @property e @<atributo>.setter).
class ProdutoCatalogo:

    def __init__(self, codigo, nome, preco_base: float, desconto_percentual: float=0.0, estoque: int=0):
        self.__codigo = codigo
        self.__nome = nome
        self.__preco_base = preco_base
        self.__desconto_percentual = desconto_percentual
        self.__estoque = estoque

    def get_nome(self):
        return self.__nome
    def set_nome(self, nome):
        if len(nome) > 0:
            self.__nome = nome
        else:
            print('Pode não man')

    def get_preco_base(self):
        return self.__preco_base
    def set_preco_base(self, preco_base):
        if self.__preco_base > 0.0:
            return True
        else: 
            print('Pode não')

    def get_desconto_percentual(self):
        return self.__desconto_percentual
    def set_desconto_percentual(self, desconto_percentual):
        if desconto_percentual > 0.0 and desconto_percentual <= 50.0:
            return True
        else: 
            print('Dá não')

    def get_estoque(self):
        return self.__estoque

    @property 
    def estoque(self):
        return self.__estoque
    
    @estoque.setter
    def estoque(self, repor_estoque):

        # excluir 1 dos _ de todos


    