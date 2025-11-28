class ActionSystem:
    def __init__(self, clan, arvore):
        self.clan=clan
        self.arvore=arvore

    def interagir_recurso(self, nome, recurso):
        # recurso dict: {'valor_neuronal':int,'processavel':bool,'fome':float}
        if recurso.get('valor_neuronal',0)>0:
            self.clan.energia_neuronal += recurso['valor_neuronal']
            self.clan.dopamina_cla = min(100, self.clan.dopamina_cla + 10)
            recurso['valor_neuronal']=0
        # process
        if recurso.get('processavel',False) and not self.arvore.is_adquirida('Processar Alimentos'):
            lider=self.clan.get_lider()
            lider.saude = max(0, lider.saude - 10)
            return 'toxic'
        else:
            lider=self.clan.get_lider()
            lider.fome = min(100, lider.fome + recurso.get('fome',10))
            return 'ok'
