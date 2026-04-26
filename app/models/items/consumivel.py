import app.models.items.item as item
import app.models.entidades.personagem as personagem
from abc import ABC, abstractmethod



class Consumivel(ABC,item.Item):
    def __init__(self,nome:str,raridade:str,valor:int,quantidade:int):
        super().__init__(nome,raridade,valor)
        self._quantidade = quantidade

    def reduzir_quantidade(self):

        if self._quantidade > 0:
            self._quantidade -= 1

    def get_quantidade(self):
        return self._quantidade
    
    def set_quantidade(self,quantidade:int):
        self._quantidade = quantidade



    def aplicar_efeito(self,personagem:personagem.Personagem):
        pass