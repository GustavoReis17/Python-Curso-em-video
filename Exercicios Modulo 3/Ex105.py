"""
Exercício 105: Faça um programa que tenha uma função notas()
que pode receber várias notas de alunos e vai retornar um dicionário
com as seguintes informações:
- Quantidade de notas
- A maior nota
- A menor nota
- A média da turma
- A situação (opcional)
"""
import time


def boletin(*notas, sit=False):
    """
    -> Função para analisar notas e situações de vários alunos.
    :param notas: uma ou mais notas dos alunos (aceita várias).
    :param sit: valor opcional, indicando se deve ou não adicionar a situação.
    :return: dicionário com várias informações sobre a turma.
    """
    # 1. Crio o dicionário de resposta
    Rsp = {}

    # 2. Uso as funções nativas do Python para análise
    Rsp['maior'] = max(notas)
    Rsp['menor'] = min(notas)
    Rsp['media'] = sum(notas) / len(notas)
    Rsp['Num'] = len(notas)

    # 3. Lógica da Situação (Só roda se sit=True)
    if sit:
        if Rsp['media'] >= 7:
            Rsp['situacao'] = 'BOA'
        elif Rsp['media'] >= 5:
            Rsp['situacao'] = 'MÉDIA'
        else:
            Rsp['situacao'] = 'RUIM'

    # 4. O PULO DO GATO: Retorno o dicionário pronto!
    return Rsp


# --- Programa Principal ---
AlunoN = []

# Loop de Leitura
while True:
    Nota = float(input('Digite as notas dos alunos: '))
    AlunoN.append(Nota)

    # Validação de Continuar [S/N]
    while True:
        opcao = str(input('Deseja continuar? [S/N] ')).upper().strip()[0]
        if opcao in 'SN':
            break
        else:
            print('Você digitou uma opção inválida. Tente novamente.')

    if opcao == 'N':
        print('Finalizando...')
        time.sleep(0.4)
        break

# --- A CHAMADA MÁGICA ---
# Eu chamo a função e guardo o retorno na variável 'Resp'.
# Uso o asterisco *AlunoN para desempacotar a lista que criei no input.
Resp = boletin(*AlunoN, sit=True)

# --- Exibição dos Resultados ---
print('=' * 50)
print(f'{"Dados dos Alunos":^50}')
print('=' * 50)

print(f'A Quantidade de notas digitadas foi: {Resp["Num"]}')
print('-' * 50)
time.sleep(1)

print(f'A Maior nota foi: {Resp["maior"]}')
print('-' * 50)
time.sleep(1)

print(f'A Menor nota foi: {Resp["menor"]}')
print('-' * 50)
time.sleep(1)

print(f'A media da turma foi: {Resp["media"]:.2f}')  # (Adicionei .2f aqui para ficar bonito)
print('-' * 50)
time.sleep(1)

# Verificação de Segurança:
# Só tento imprimir a situação se ela EXISTIR dentro do dicionário.
if 'situacao' in Resp:
    print(f'A situação da turma foi: {Resp["situacao"]}')
print('=' * 50)