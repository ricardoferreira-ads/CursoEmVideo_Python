"""Escreva um programa que leia dois números inteiros e compare-os mostando na tela uma mensagem:

- O primeiro é o maior
- O segundo é o maior
- não existe valor maior, os dois sao iguais
"""
num1 = int(input("Insira um número inteiro: "))
num2 = int(input("Insira outro número inteiro: "))

if num1 > num2:
    print("O primeiro é o maior.")
elif num2 > num1:
    print("O segundo é o maior")
else:
    print("Não existe valor maior, os dois sao iguais")

