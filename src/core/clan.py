from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class MembroCla:
    nome: str
    geracao: int = 1
    saude: float = 100.0
    fome: float = 100.0
    sono: float = 100.0
    forca: int = 5
    reacao: int = 5
    tem_prole: bool = False

    def esta_vivo(self):
        return self.saude > 0

@dataclass
class Cla:
    membros: List[MembroCla] = field(default_factory=list)
    energia_neuronal: int = 0
    dopamina_cla: float = 50.0
    localizacao_nome: str = "O Jardim Original (Eden)"

    def get_lider(self):
        if self.membros:
            return self.membros[0]
        raise Exception("Clã extinto")
