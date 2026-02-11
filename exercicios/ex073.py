times = ('Coritiba', 'Goiás', 'Criciúma', 'Chapecoense', 'Remo', 'Cuiabá',
         'Novorizontino', 'Athletico-PR', 'Avaí', 'Vila Nova', 'CRB',
         'Operário-PR', 'Atlético-GO', 'Ferroviária', 'Athletic Club',
         'Botafogo-SP', 'América-MG', 'Volta Redonda', 'Amazonas', 'Paysandu')
print('-=' * 15)
print(f'Classificação Brasileirão Série B [25ª Rodada]: {times}')
print('-=' * 15)
print(f'O G4 atual: {times[:4]}')
print('-=' * 15)
print(f'O Z4 atual: {times[-4:]}')
print('-=' * 15)
print(f'Times em ordem alfabética: {sorted(times)}')
print('-=' * 15)
print(f'O Coritiba está na {times.index('Coritiba')+1}ª posição.')