import json, os
SAVE_FILE = 'hortus_save.json'

def save_state(clan, arvore):
    data = {}
    data['clan'] = {
        'membros': [m.__dict__ for m in clan.membros],
        'energia_neuronal': clan.energia_neuronal,
        'dopamina_cla': clan.dopamina_cla,
        'local': clan.localizacao_nome
    }
    data['habilidades'] = {k:v.adquirida for k,v in arvore.habilidades.items()}
    with open(SAVE_FILE,'w') as f:
        json.dump(data,f,indent=2)
    print('Saved to', SAVE_FILE)

def load_state(clan, arvore):
    if not os.path.exists(SAVE_FILE):
        return False
    with open(SAVE_FILE,'r') as f:
        data=json.load(f)
    clan.membros=[]
    for m in data['clan']['membros']:
        from src.core.clan import MembroCla
        clan.membros.append(MembroCla(**m))
    clan.energia_neuronal=data['clan']['energia_neuronal']
    clan.dopamina_cla=data['clan']['dopamina_cla']
    clan.localizacao_nome=data['clan']['local']
    for k,v in data['habilidades'].items():
        if k in arvore.habilidades:
            arvore.habilidades[k].adquirida=v
    print('Loaded game state')
    return True
