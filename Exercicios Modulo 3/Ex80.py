Valores = list()
compara = list()
for i in range(0, 5):
    Valor = int(input('Digite um valor: '))
    if i == 0:
        Valores.insert(i, Valor)
        compara.insert(i, Valor)
    else:
        pos = 0
        while pos < len(Valores) and Valores[pos] < Valor:
            pos = pos + 1
        Valores.insert(pos, Valor)

print('=' * 50)
print('Valores digitados em ordem crescente: ',end = '')
for c in range (len(Valores)):
    print(Valores[c], end=' ')
print('\n' + '=' * 50)