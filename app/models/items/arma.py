import app.models.items.consumivel as consumivel
import app.models.entidades.personagem as personagem

class Arma(consumivel.Consumivel):
    def __init__(self,nome:str,raridade:str,valor:int,quantidade:int,buff:int):
        super().__init__(nome,raridade,valor,quantidade)
        self._buff = buff

    def aplicar_efeito(self,personagem:personagem.Personagem):
        
        if self._quantidade > 0:
            personagem.set_buff_dano_temp(self._buff)
            self.reduzir_quantidade()
        else:
            print(f"Sem {self._nome} para usar")

    
    def exibir_detalhes(self):
        super().exibir_detalhes()
        print(f'Buff: {self._buff}')

    def get_buff(self):
        return self._buff

    def set_buff(self,buff:int):
        self._buff = buff