"""
Faça um prorama que leia o ano de nascimento de um jovem e informe, de acordo com a sua idade:

- Se ele ainda vai se alistar ao serviço militar.
- Se é a hora de se alistar.
- Se já passou do tempo do alistamento.

Seu programa tambem deverá mostrar o tempo que falta ou passou do prazo.
"""
from datetime import date
anoNasc = int(input("Informe o ano de seu nascimento: "))

ano = date.today().year
idade = ano - anoNasc

if idade == 18:
    print("Já é a hora de se alistar.")
elif idade > 18:
    print(f"Você já passou em {idade - 18} ano(s) do tempo do alistamento.")  
else:
    print(f"Você ainda deverá se alistar ao serviço militar. Você ainda tem {18 - idade} ano(s) para apresentar-se ao serviço militar")  
