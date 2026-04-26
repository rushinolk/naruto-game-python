import app.models.mecanicas.atributos as atributos
import app.models.items.item as item

class Equipamento(item):

    def __init__(self,nome:str,raridade:str,slot:str,valor:int,buff:atributos,graduacao_requerida:str):
        super().__init__(nome,raridade,valor)
        self.slot = slot
        self.buff = buff
        self.graduacao_requerida = graduacao_requerida

    def exibir_detalhes(self):
        super().exibir_detalhes()
        print(f'Slot: {self.slot} - Buff: {self.buff} - Graduação Requerida: {self.graduacao_requerida}')

    def get_slot(self):
        return self.slot

    def get_buff(self):
        return self.buff

    def get_graduacao_requerida(self):
        return self.graduacao_requerida

    def set_slot(self,slot:str):
        self.slot = slot

    def set_buff(self,buff:atributos):
        self.buff = buff

    def set_graduacao_requerida(self,graduacao_requerida:str):
        self.graduacao_requerida = graduacao_requerida
        