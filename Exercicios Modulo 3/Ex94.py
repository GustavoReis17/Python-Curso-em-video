import time
Pessoa = {}
Lista_Pessoa = []
Soma = 0

print('#' * 50)
print(f'{"Cadastro de Pessoas":^50}')
print('#' * 50)
while True:
    Pessoa['Nome'] = str(input('Digite o nome da pessoa: ')).strip().title()
    while True:
        Pessoa['Sexo'] = str(input('Digite seu sexo (M/F): ')).strip().upper()[0]
        if Pessoa['Sexo'] in 'MF':
            break
        print('Por favor, digite apenas M ou F.')
    Pessoa['Idade'] = int(input('Digite sua idade: '))
    Lista_Pessoa.append(Pessoa.copy())
    while True:
        opcao = str(input('Deseja continuar? [S/N] ')).upper().strip()[0]
        if opcao == 'S' or opcao == 'N':
            break
        else:
            print('Você digitou uma opção invalida. Tente novamente.')
    if opcao == 'N':
        print('Finalizando...')
        print('=' * 30)
        time.sleep(0.4)
        break

print(f'Pessoas cadastradas: {len(Lista_Pessoa)}')
print('=' * 50)
time.sleep(1)
for i in Lista_Pessoa:
    Soma += i['Idade']
Media = Soma / len(Lista_Pessoa)
print(f'A media de idade: {Media:.2f} Anos')
time.sleep(1)
print('=' * 40)
print(f'{"Mulheres Cadastradas":^40}')
print('=' * 40)
print('-' * 40)
for i in Lista_Pessoa:
    if i['Sexo'] == 'F':
        for k, v in i.items():
            print(f'{k} = {v}; ', end='')
        print('\n' + '-' * 40)
time.sleep(1)
print('=' * 40)
print(f'{"Pessoas com idade Acima da media":^40}')
print('=' * 40)
print('-' * 40)
for i in Lista_Pessoa:
    if i['Idade'] > Media:
        for k, v in i.items():
            print(f'{k} = {v}; ', end='')
        print('\n' + '-' * 40)

