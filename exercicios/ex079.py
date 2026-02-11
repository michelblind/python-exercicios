lista = []
while True:
    n = int(input('Digite um valor: '))
    if n not in lista:
        lista.append(n)
        print('Valor adicionado com sucesso.')
    else:
        print('Valor duplicado, não será adicionado.')
    c = str(input('Deseja continuar?[S/N] ')).strip().upper()[0]
    while c not in 'SN':
        c = str(input('Deseja continuar?[S/N] ')).strip().upper()[0]
    if c == 'N':
        break
print(f'Você digitou os valores {sorted(lista)}')

