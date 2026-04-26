

class Atributos:


    def __init__(self,taijutsu:int,ninjutsu:int,genjutsu:int,forca:int,agilidade:int,energia:int,inteligencia:int,selo:int,resistencia:int):
        self.taijutsu = taijutsu
        self.ninjutsu = ninjutsu
        self.genjutsu = genjutsu
        self.forca = forca
        self.agilidade = agilidade
        self.energia = energia
        self.inteligencia = inteligencia
        self.selo = selo
        self.resistencia = resistencia


    def __init__(self):
        pass

    # FORMULAS    
    def get_max_hp(self):
        return self.energia * 8
    
    def get_max_chakra(self):
        return (self.energia * 4) + (self.ninjutsu * 7) + (self.genjustsu * 7)
    
    def get_max_stamina(self):
        return (self.energia * 4) + (self.taijutsu * 14)
    
    def get_ataque_tai(self):
        return self.forca / 2
    
    def get_ataque_nin(self):
        return self.inteligencia / 2
    
    def get_defesa(self):
        return self.resistencia / 2
    
    def get_perfurasao(self):
        return self.agilidade / 1
    
    def get_precisao(self):
        return self.selo / 1

    # GETTERS
    def get_taijutsu(self):
        return self.taijutsu    

    def get_ninjutsu(self):
        return self.ninjutsu
    
    def get_genjutsu(self):
        return self.genjutsu
    
    def get_forca(self):
        return self.forca
    
    def get_agilidade(self):
        return self.agilidade
    
    def get_energia(self):
        return self.energia
    
    def get_inteligencia(self):
        return self.inteligencia
    
    def get_selo(self):
        return self.selo
    
    def get_resistencia(self):
        return self.resistencia
    
    # SETTERS
    def set_taijutsu(self,taijutsu:int):
        self.taijutsu = taijutsu

    def set_ninjutsu(self,ninjutsu:int):
        self.ninjutsu = ninjutsu
    
    def set_genjutsu(self,genjutsu:int):
        self.genjutsu = genjutsu

    def set_forca(self,forca:int):
        self.forca = forca

    def set_agilidade(self,agilidade:int):
        self.agilidade = agilidade

    def set_energia(self,energia:int):
        self.energia = energia

    def set_inteligencia(self,inteligencia:int):
        self.inteligencia = inteligencia

    def set_selo(self,selo:int):
        self.selo = selo

    def set_resistencia(self,resistencia:int):
        self.resistencia = resistencia

        