import random
import app.models.entidades.personagem as personagem
import app.models.mecanicas.atributos as atributos


class NPC (personagem.Personagem):
    def __init__(self,nome:str,atributos:atributos,xp_nivel_recompensa:int,max_xp_treino:int,max_gold
    :int):
        super().__init__(nome,atributos)
        self._xp_nivel_recompensa = xp_nivel_recompensa
        self._max_xp_treino = max_xp_treino
        self._max_gold = max_gold


    
    def dropar_recompensa(self,player:personagem.Personagem):
        xp_treino_drop = random.randint(0,self._max_xp_treino)
        gold_drop = random.randint(0,self._max_gold)

        player.ganhar_xp_treino(xp_treino_drop)
        player.ganhar_xp_nivel(self._xp_nivel_recompensa)
        player.ganhar_gold(gold_drop)