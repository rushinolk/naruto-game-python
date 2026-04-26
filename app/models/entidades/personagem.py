from abc import ABC
import app.models.mecanicas.atributos as atributos


class Personagem(ABC):
    
    def __init__(self,nome:str,nivel:int,atributos:atributos,buffDanoTemp:int):
        self._nome = nome
        self._nivel = nivel
        self._hpAtual = atributos.get_max_hp()
        self._chakraAtual = atributos.get_max_chakra()        
        self._staminaAtual = atributos.get_max_stamina()
        self._atributos = atributos
        self._buffDanoTemp = buffDanoTemp
        

    
    def recebe_dano(self,dano:int):
        self.hpAtual -= dano
  

    def is_live(self):
        return True if self.hpAtual > 0 else False

    def gastar_chakra(self,custo:int):
        self.chakraAtual -= custo

    def gastar_stamina(self,custo:int):
        self.staminaAtual -= custo


    def get_buff_dano_temp(self):
        return self.buffDanoTemp
    
    def set_buff_dano_temp(self,buffDanoTemp:int):
        self.buffDanoTemp = buffDanoTemp


    def resetar_buff_temp(self):
        self.buffDanoTemp = 0


