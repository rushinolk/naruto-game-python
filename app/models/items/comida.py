import app.models.items.consumivel as consumivel
import app.models.entidades.personagem as personagem

class Arma(consumivel.Consumivel):
    def __init__(self,nome:str,raridade:str,valor:int,quantidade:int,pontos_cura:int):
        super().__init__(nome,raridade,valor,quantidade)
        self._pontos_cura = pontos_cura

    def aplicar_efeito(self,personagem:personagem.Personagem):
        if self._quantidade > 0:


            cura_hp = personagem.hpAtual + self._pontos_cura
            if cura_hp > personagem.atributos.get_max_hp():
                cura_hp = personagem.atributos.get_max_hp()
            personagem.set_hp_atual(cura_hp)

            cura_chakra = personagem.chakraAtual + self._pontos_cura
            if cura_chakra > personagem.atributos.get_max_chakra():
                cura_chakra = personagem.atributos.get_max_chakra()
            personagem.set_chakra_atual(cura_chakra)

            cura_stamina = personagem.staminaAtual + self._pontos_cura
            if cura_stamina > personagem.atributos.get_max_stamina():
                cura_stamina = personagem.atributos.get_max_stamina()
            personagem.set_stamina_atual(cura_stamina)


            self.reduzir_quantidade()
            print(f"{self._nome} curou {self._pontos_cura} de HP, {self._pontos_cura} de Chakra e {self._pontos_cura} de Stamina")


        else:
            print(f"Sem {self._nome} para usar")

    def get_pontos_cura(self):
        return self._pontos_cura

    def set_pontos_cura(self,pontos_cura:int):
        self._pontos_cura = pontos_cura

    def exibir_detalhes(self):
        super().exibir_detalhes()
        print(f'Pontos de Cura: {self._pontos_cura}')