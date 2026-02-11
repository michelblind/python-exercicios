#Aprimore o desafio anterior, mostrando no final:
#A)A soma de todos os valores pares digitados.
#B)A soma dos valores da terceira coluna.
#C)O maior valor da segunda linha.

matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
spar = mai = scol = 0

for l in range(0, 3):  #um for para linha
    for c in range(0, 3):  #um for para coluna
        matriz[l][c] = int(input(f'Digite um valor para [{l}, {c}]: '))

print('-=' * 30)    #Os primeiros FOR foram para alimentação dos dados, agora usarem outros FOR para mostrar a info.
for l in range(0, 3):
    for c in range(0, 3):
        print(f'[{matriz[l][c]:^5}]', end='')
        if matriz[l][c] % 2 == 0:
            spar = spar + matriz[l][c]
    print()  #quebrar a linha

print(f'A soma de todos os valores pares digitados é {spar}')
for l in range(0, 3):
    scol = scol + matriz[l][2]
print(f'A soma dos valores da terceira coluna é {scol}')
for c in range(0, 3):
    if c == 0:
        mai = matriz[1][c]
    elif matriz[1][c] > mai:
        mai = matriz[1][c]
print(f'O valor maior valor da segunda linha é {mai}')