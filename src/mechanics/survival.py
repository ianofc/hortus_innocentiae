import random
class SurvivalSystem:
    def __init__(self, clan, arvore):
        self.clan=clan
        self.arvore=arvore

    def aplicar_ciclo(self):
        # simple: decrease hunger, adjust dopamine by bioma unknown
        for m in self.clan.membros:
            m.fome = max(0, m.fome - 2)
            if m.fome==0:
                m.saude = max(0, m.saude - 2)
        # random guide chance
        if random.random() < 0.02:
            self.clan.dopamina_cla = min(100, self.clan.dopamina_cla + 20)
            self.clan.energia_neuronal += 30
            return 'sinal'
        return None
