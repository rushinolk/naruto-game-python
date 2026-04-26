from enum import Enum, IntEnum

class Graduacao(IntEnum):
    ESTUDANTE = 1
    GENIN = 2
    CHUNIN = 3
    JONIN = 4
    ANBU = 5
    SANNIN = 6
    KAGE = 7

class Slot(Enum):
    BANDANA = "cabeça"
    COLETE = "tronco"
    LUVA = "braços"
    CALCA = "pernas"
    BOTA = "pés"