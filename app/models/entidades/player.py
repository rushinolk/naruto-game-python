
import app.models.entidades.personagem as personagem
import app.models.mecanicas.atributos as atributos
import app.models.mecanicas.inventario as inventario
import app.models.mecanicas.enums as enums


class Player(personagem.Personagem):
    def __init__(self,nome:str,nivel:int,atributos:atributos,buffDanoTemp:int,especialidade:str,inventario:inventario):
        super().__init__(nome,nivel,atributos,buffDanoTemp)
        self._especialidade = especialidade
        self.bijuus = []
        self.jutsus = []
        self._inventario = inventario
        self.__bandana = None
        self.__colete = None
        self.__luva = None
        self.__calca = None
        self.__bota = None

        
    def get_atributos_totais(self):
        total = atributos()

        total.set_taijutsu(self._atributos.get_taijutsu())
        total.set_ninjutsu(self._atributos.get_ninjutsu())
        total.set_genjutsu(self._atributos.get_genjutsu())
        total.set_forca(self._atributos.get_forca())
        total.set_agilidade(self._atributos.get_agilidade())
        total.set_energia(self._atributos.get_energia())
        total.set_inteligencia(self._atributos.get_inteligencia())
        total.set_selo(self._atributos.get_selo())
        total.set_resistencia(self._atributos.get_resistencia())

        equipamentos = [self.__bandana,self.__colete,self.__calca,self.__bota,self.__luva]

        for equipamento in equipamentos:
            total.set_taijutsu(total.get_taijutsu() + equipamento.get_buff().get_taijutsu())
            total.set_ninjutsu(total.get_ninjutsu() + equipamento.get_buff().get_ninjutsu())
            total.set_genjutsu(total.get_genjutsu() + equipamento.get_buff().get_genjutsu())
            total.set_forca(total.get_forca() + equipamento.get_buff().get_forca())
            total.set_agilidade(total.get_agilidade() + equipamento.get_buff().get_agilidade())
            total.set_energia(total.get_energia() + equipamento.get_buff().get_energia())
            total.set_inteligencia(total.get_inteligencia() + equipamento.get_buff().get_inteligencia())
            total.set_selo(total.get_selo() + equipamento.get_buff().get_selo())
            total.set_resistencia(total.get_resistencia() + equipamento.get_buff().get_resistencia())

        return total
    


    def equipar(self, novo_item):
        # Verificação de Graduação (Comparação direta graças ao IntEnum)
        if self.graduacao < novo_item.req_graduacao:
            print(f"Graduação insuficiente! Exige: {novo_item.req_graduacao.name}")
            return

        # O "Switch Case" do Python
        match novo_item.slot:
            case novo_item.slot.BANDANA:
                self.__bandana = novo_item
                print(f"Você colocou {novo_item.nome} na cabeça.")
            case novo_item.slot.COLETE:
                self.__colete = novo_item
                print(f"Você vestiu {novo_item.nome} no tronco.")
            case novo_item.slot.LUVA:
                self.__luva = novo_item
                print(f"Você colocou {novo_item.nome} nos braços.")
            case novo_item.slot.CALCA:
                self.__calca = novo_item
                print(f"Você vestiu {novo_item.nome} nas pernas.")
            case novo_item.slot.BOTA:
                self.__bota = novo_item
                print(f"Você calçou {novo_item.nome} nos pés.")
            case _:
                print("Slot inválido!")