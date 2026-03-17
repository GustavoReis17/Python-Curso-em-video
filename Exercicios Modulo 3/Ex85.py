"""
Exercício 085: Crie um programa onde o usuário possa
digitar sete valores numéricos e cadastre-os em uma
lista única que mantenha separados os valores pares e ímpares.
No final, mostre os valores pares e ímpares em ordem crescente.
"""

# 1. O Pulo do Gato!
#    Eu começo UMA lista, que já tem DUAS listas vazias dentro:
#    Numeros[0] vai ser a "gaveta" dos Pares
#    Numeros[1] vai ser a "gaveta" dos Ímpares
Numeros = [[], []]

# 2. Criei o loop para rodar 7 vezes
for c in range(1, 8):
    Valor = int(input(f'Digite o {c}º valor: '))

    # 3. A Lógica da Separação
    #    Eu checo se o valor é Par...
    if Valor % 2 == 0:
        # Se for, eu adiciono na 'gaveta' 0 (Pares)
        Numeros[0].append(Valor)
    else:
        # Se não for, eu adiciono na 'gaveta' 1 (Ímpares)
        Numeros[1].append(Valor)

print('=' * 50)
print(f'{"Lista finalizada com sucesso !":^50}')
print('=' * 50)

# 4. A Mágica da Ordenação
#    Eu uso o '.sort()' para ordenar a lista 'Pares' (que é a Numeros[0])
#    (O .sort() mexe na lista original, o sorted() criaria uma cópia)
Numeros[0].sort()
#    E ordeno a lista 'Ímpares' (a Numeros[1])
Numeros[1].sort()

# 5. Impressão Final
#    Eu varro a lista de pares (Numeros[0])
print(f'Os valores Pares digitados foram:', end=' ')
for i in (Numeros[0]):
    print(f'{i} ', end=' ')
print('\n' + '-' * 50)

#    Eu varro a lista de ímpares (Numeros[1])
print(f'Os valores Impares digitados foram:', end=' ')
for n in (Numeros[1]):
    print(f'{n} ', end=' ')
print('\n' + '-' * 50)