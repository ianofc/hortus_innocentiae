import random
class CommunicationSystem:
    def __init__(self, clan, arvore):
        self.clan=clan
        self.arvore=arvore

    def emitir_comando(self, comando):
        if not self.arvore.is_adquirida('Devoção ao Nome'):
            return False
        eficacia=0.5 + (self.clan.dopamina_cla - 50)/200.0
        if random.random() < eficacia:
            self.clan.energia_neuronal += 10
            return True
        else:
            self.clan.dopamina_cla = max(0, self.clan.dopamina_cla - 5)
            return False
