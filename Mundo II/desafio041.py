"""A Confederação Nascional de natação precisa de um programa que leia o ano de nascimento de um atleta e mostra sua categoria,de acordo com a idade?

- Até 9 anos: MIRIM
- Até 14 anos: INFANTIL
- Até 19 anos: JUNIOR
- Até 20 anos: SENIOR
- Acima: MASTER

"""
from datetime import date

anoNasc = int(input('Informe sua idade: '))

anoAtual = date.today().year
idade = anoAtual - anoNasc

if idade <= 9:
    print(f'Você tem {idade} anos. Você está na categoria MIRIM')
elif idade <= 14:
    print(f'Você tem {idade} anos. Você está na categoria INFANTIL')
elif idade <= 19:
    print(f'Você tem {idade} anos. Você está na categoria JUNIOR')
elif idade <= 20:
    print(f'Você tem {idade} anos. Você está na categoria SENIOR')
else:
    print(f'Você tem {idade} anos. Você está na categoria MASTER')    


