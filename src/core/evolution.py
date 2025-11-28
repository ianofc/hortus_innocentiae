from dataclasses import dataclass, field
from typing import Dict

@dataclass
class Habilidade:
    nome: str
    custo_neuronal: int
    descricao: str
    adquirida: bool = False

class ArvoreNeuronal:
    def __init__(self):
        self.habilidades: Dict[str, Habilidade] = {}
        self._inicializar()

    def _inicializar(self):
        # minimal sample of abilities
        data = [
            ('Bipedalismo', 100, 'Permite usar as mãos.'),
            ('Mãos Precisas', 150, 'Permite fabricar ferramentas.'),
            ('Processar Alimentos', 150, 'Evita intoxicação.'),
            ('Devoção ao Nome', 100, 'Nomear e obter grande dopamina.')
        ]
        for nome,custo,desc in data:
            self.habilidades[nome] = Habilidade(nome,custo,desc)

    def is_adquirida(self,nome):
        h=self.habilidades.get(nome)
        return h.adquirida if h else False

    def tentar_adquirir(self,nome,energia):
        h=self.habilidades.get(nome)
        if not h or h.adquirida:
            return False,energia
        if energia>=h.custo_neuronal:
            h.adquirida=True
            return True, energia-h.custo_neuronal
        return False, energia

    def fixar_conhecimento(self):
        adquiridas=[n for n,h in self.habilidades.items() if h.adquirida]
        return adquiridas
