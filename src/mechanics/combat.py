import random, time
class CombatSystem:
    def __init__(self, clan, arvore):
        self.clan=clan
        self.arvore=arvore
        self.in_combat=False
        self.predador_name=None
        self.max_time=3.0
        self.start_time=0.0

    def iniciar_encontro(self, predador_name):
        self.in_combat=True
        self.predador_name=predador_name
        # compute max_time based on leader reaction and dopamine
        lider=self.clan.get_lider()
        base=3.0 - (lider.reacao * 0.15)
        dop= self.clan.dopamina_cla
        if dop<30: base*=0.8
        self.max_time=max(0.8, base)
        self.start_time=time.time()
        return self.max_time

    def verificar_reacao(self, action_time):
        # action_time = time when player pressed
        if not self.in_combat:
            return None
        elapsed=action_time - self.start_time
        progresso=elapsed/self.max_time
        # Determine zone
        if progresso<=0.2:
            result='perfeito'
            dano_mult=2.0
            dop=15
        elif progresso<=0.6:
            result='normal'
            dano_mult=1.0
            dop=5
        elif progresso<=1.0:
            result='atrasado'
            dano_mult=0.5
            dop=-5
        else:
            result='falha'
            dano_mult=0
            dop=-10
        # apply rewards/penalties
        self.clan.dopamina_cla = max(0, min(100, self.clan.dopamina_cla + dop))
        # basic outcome
        self.in_combat=False
        return {'outcome':result,'dano_mult':dano_mult,'dop':dop}
