"""Escreva um programa que leia um numero inteiro qualquer e peça para o usuario escolher qual será a base de conversão:

-1 para binario
-2 para octal
-3 para hexadecimal
"""
import os
num = int(input("Insira um número qualquer: "))

menu = True

while menu:
    
    opcao = int(input("""Escolha uma opção: 
-1 para binario
-2 para octal
-3 para hexadecimal
-0 para sair.
"""))
    os.system('cls')
    if opcao >= 0 and opcao <= 3:
        if opcao == 1:
            print("O número {} em Binario {}".format(num, bin(num)[2:]))
        elif opcao == 2:
            print("O número {} em Octadecimal {}".format(num, oct(num)[2:]))
        elif opcao == 3:
            print("O número {} em Hexadecimal {}".format(num, hex(num)[2:]))
        elif opcao == 0:
            print("Você escolheu sair.")
            menu = False
    else:
        print("Opção Invaida")