"""Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC e mostre seu status, de acordo com a tabela abaixo:

- Abaixo de 18.5: Abaixo do peso
- Entre 18.5 e 25: Peso Ideal
- 25 até 30: Sobrepeso
- 30 até 40: Obesidade
- Acima de 40> Obesidade Mórbida
"""

peso = float(input('Insira seu peso: '))
altura = float(input('Insira sua altura: '))

imc = peso / (altura**2)

if imc < 18.5:
    print(f'Você está clasificado como BAIXO PESO. Seu IMC é : <{imc:.2f}>')
elif imc >= 18.5 and imc < 25:
   print(f'Você está clasificado como PESO IDEAL. Seu IMC é : <{imc:.2f}>')
elif imc >= 25 and imc < 30:
   print(f'Você está clasificado como SOBREPESO. Seu IMC é : <{imc:.2f}>')
elif imc >= 30 and imc < 40:
   print(f'Você está clasificado como OBESIDADE. Seu IMC é : <{imc:.2f}>')
elif imc >= 40:
   print(f'Você está clasificado como OBESIDADE MÓRBIDA. Seu IMC é : <{imc:.2f}>')      
