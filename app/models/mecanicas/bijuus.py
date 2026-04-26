import app.models.mecanicas.atributos as atributos

class Bijuu():

    def __init__(self,nome:str,buff:atributos,fragmentos_necessarios:int):
        self._nome = nome
        self._buff = buff
        self._fragmentos_necessarios = fragmentos_necessarios
        self._fragmentos_atual = 0
        self._is_ativa = False


    def ativar_bijuu(self):
        self._is_ativa = True if self._fragmentos_atual >= self._fragmentos_necessarios else False

    
    def desativar_bijuu(self):
        self._is_ativa = False


    def adicionar_fragmento(self,quantidade:int):
        self._fragmentos_atual += quantidade


    def remover_fragmento(self,quantidade:int):
        self._fragmentos_atual -= quantidade
    

    def get_fragmentos_atual(self):
        return self._fragmentos_atual
    

    def get_fragmentos_necessarios(self):
        return self._fragmentos_necessarios
    

    def get_is_ativa(self):
        return self._is_ativa
    
    def get_buff(self):
        return self._buff
    
    def get_nome(self):
        return self._nome
    
    