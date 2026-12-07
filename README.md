<h1 align="center">🐍 Estudos de Python: do básico à Orientação a Objetos</h1>

<p align="center">
  Minhas soluções para os exercícios do curso de <strong>Python 3</strong> do <a href="https://www.cursoemvideo.com" target="_blank">Curso em Vídeo</a>, do professor Gustavo Guanabara, e para os desafios de Orientação a Objetos que fiz em seguida.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"/>
  <img src="https://img.shields.io/badge/Rich-000000?style=for-the-badge" alt="Rich"/>
</p>

## 📂 O que tem em cada pasta

| Pasta | Conteúdo |
|-------|----------|
| `Exercicios Modulo 1` | Fundamentos: tipos primitivos, operadores, condicionais simples e módulos |
| `Exercicios Modulo 2` | Estruturas de controle: `if/elif/else`, laços `for` e `while`, interrupções |
| `Exercicios Modulo 3` | Estruturas compostas: tuplas, listas, dicionários, funções, módulos e tratamento de erros |
| `Exercicios Modulo POO` | 25 desafios de Orientação a Objetos e 2 CRUDs com banco de dados SQLite |

## 🧱 Orientação a Objetos

Depois do curso, pratiquei POO com desafios que vão de classes simples até padrões de projeto. Alguns que mostram bem o que aprendi:

| Desafio | O que resolve | Conceito |
|---------|---------------|----------|
| 25 · Transportes | Calcula o frete de caminhão, moto e drone, cada um com sua regra | Herança e polimorfismo |
| 26 · Funcionários | Calcula o salário de horista e mensalista a partir de uma classe base | Classes abstratas |
| 30 · Senha | Guarda a senha como hash SHA-256 em vez do texto | Encapsulamento e segurança |
| 32 · Banco | Conta bancária que só aceita saques e depósitos válidos | Atributos privados e regras de negócio |
| 36 · Pagamentos | Finaliza uma compra por Pix, boleto ou cartão sem saber qual foi escolhido | Padrão Strategy |
| 38 · Carrinho | Carrinho de compras com vários produtos | Agregação entre classes |
| 39 · Validador | Valida e-mail e senha com regras separadas | Strategy e type hints |
| 40 · Exportar | Exporta os mesmos dados em JSON ou XML | Interfaces com classes abstratas |

Os 2 CRUDs usam **SQLite**: um cadastra, lista, edita e apaga pessoas, e o outro consulta amigos pelo nome e calcula a idade a partir da data de nascimento. Os arquivos de banco não estão no repositório porque têm dados pessoais; o CRUD de cadastro cria o banco sozinho na primeira execução.

## ▶️ Como executar

```bash
python -m venv venv
venv\Scripts\activate
pip install rich
python "Exercicios Modulo 1/Ex1.py"
```

Os desafios de POO com mais de um arquivo rodam pelo `__main__.py` de cada pasta.

---

Feito por [Gustavo Reis](https://github.com/GustavoReis17) · [LinkedIn](https://www.linkedin.com/in/gustavo-reis-2b2694270/)
