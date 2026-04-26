from abc import ABC

class Item(ABC):
    def __init__(self,nome:str,raridade:str,descricao:str,valor:int):
        self._nome = nome
        self._descricao = descricao
        self._valor = valor
        self._raridade = raridade

    def exibir_detalhes(self):
        print(f'Nome: {self._nome} - Raridade: {self._raridade} - Descrição: {self._descricao} - Valor: {self._valor}')

    def get_nome(self):
        return self._nome

    def get_valor(self):
        return self._valor

    def get_raridade(self):
        return self._raridade

    def set_nome(self,nome:str):
        self._nome = nome

    def set_valor(self,valor:int):
        self._valor = valor

    def set_raridade(self,raridade:str):
        self._raridade = raridade

    