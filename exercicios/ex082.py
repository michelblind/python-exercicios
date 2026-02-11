#Crie um programa que vai ler vários números e colocar em uma lista.
#Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados, respectivamente.
#Ao final, mostre o conteúdo das três listas geradas.

lista = []
listapar = []
listaimp = []

while True:
    n = int(input('Digite um valor: '))
    lista.append(n)

    if n % 2 == 0:
        listapar.append(n)
    else:
        listaimp.append(n)

    continuar = input('Quer continuar? [S/N] ').strip().upper()
    if continuar == 'N':
        break

print('-=' * 30)
print(f'Lista completa: {lista}')
print(f'Lista de pares: {listapar}')
print(f'Lista de ímpares: {listaimp}')



