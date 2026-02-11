total = milmais = menor = cont = 0
barato = ' '

while True:
    print('-' * 18)
    print('LOJA SUPER BARATÃO')
    print('-' * 18)
    produto = str(input('Nome do produto: '))
    preco = float(input('Preço: R$'))
    cont = cont + 1
    total = total + preco
    if preco >= 1000:
        milmais = milmais + 1
    if cont == 1 or preco < menor: #Na primeira contagem o preço vira o menor, depois atualiza.
        menor = preco
        barato = produto #Você coloca tudo junto no começo, primeiro preço é o mais barato e o nome. Depois atualiza.
    c = ' '
    while c not in 'SN':
        c = str(input('Deseja continuar?[S/N] ')).strip().upper()[0]
    if c == 'N':
        break
print(f'O total da compra foi R${total:.2f}.')
print(f'Temos {milmais} produtos custando mais de R$1000.00.')
print(f'O produto mais barato foi {barato} que custa R${menor:.2f}.')
