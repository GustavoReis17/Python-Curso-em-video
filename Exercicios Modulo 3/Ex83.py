"""
Exercício 083: Crie um programa onde o usuário digite uma
expressão qualquer que use parênteses. Seu aplicativo
deverá analisar se a expressão passada está com os
parênteses abertos e fechados na ordem correta.
"""

#    Eu SÓ leio ela para uma variável string.
Expressao = str(input('Digite uma expressão: '))

# 2. Criei uma 'Pilha' (lista) SÓ para os parênteses.
Pilha = []

# 3. Agora sim, eu faço o 'for' na STRING 'Expressao', letra por letra
for c in Expressao:

    # 4. REGRA 1: Se for '(', eu ADICIONO na pilha
    if c == '(':
        Pilha.append('(')

    # 5. REGRA 2: Se for ')', eu tenho que checar...
    elif c == ')':

        # eu achei um ')' sobrando! Erro na hora!
        if len(Pilha) == 0:
            Pilha.append(')')  # Eu "forço" a pilha a ficar com um item
            break  # E quebro o 'for', porque já tá errado
        else:
            # Se a pilha NÃO tá vazia, eu "estouro" (removo) o último '('.
            Pilha.pop()

        # --- Fim do Loop ---
# 6. REGRA FINAL:
#    Se, no final, a 'Pilha' estiver LIMPA (len == 0),
#    é porque todo '(' achou seu ')'.
print('=' * 30)
if len(Pilha) == 0:
    print('Sua expressão está VÁLIDA!')
else:
    # Se sobrou coisa (ou o ')' que eu forcei, ou '(' que não fechou)
    print('Sua expressão está INVÁLIDA!')
print('=' * 30)