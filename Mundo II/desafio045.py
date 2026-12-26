"""Crie um programa que faça o computador jogar JOKENPÔ com você

1. Gestos:
	• Pedra: mão fechada.
	• Papel: mão aberta.
	• Tesoura: dedos indicador e médio estendidos em "V".

    2. Quem ganha a rodada:
	• Pedra quebra tesoura.
	• Tesoura corta papel.
	• Papel embrulha pedra.

"""
import random

opcaoUser = input("""Escolha: 
   • Pedra.
   • Papel.
   • Tesoura.
   -->   """ ).strip().capitalize()
opcoes = ('Pedra','Papel','Tesoura')
cpu = random.randint(0, 2)
opcaoCPU = str(opcoes[cpu])

if opcaoUser == 'Pedra':
    if opcaoCPU == 'Pedra':
        print('EMPATE. O usuário jogou {} e o CPU jogou {}'.format(opcaoUser, opcaoCPU))
    elif opcaoCPU == 'Papel':
        print('CPU VENCEU. --> Papel embrulha pedra. O usuário jogou {} e o CPU jogou {}'.format(opcaoUser, opcaoCPU))
    elif opcaoCPU == 'Tesoura':
        print('USUÁRIO VENCEU. --> Pedra quebra tesoura. O usuário jogou {} e o CPU jogou {}'.format(opcaoUser, opcaoCPU))
elif opcaoUser == 'Papel':
    if opcaoCPU == 'Pedra':
        print('USUÁRIO VENCEU. --> Papel embrulha pedra. O usuário jogou {} e o CPU jogou {}'.format(opcaoUser, opcaoCPU))
    elif opcaoCPU == 'Papel':
        print('EMPATE. O usuário jogou {} e o CPU jogou {}'.format(opcaoUser, opcaoCPU))
    elif opcaoCPU == 'Tesoura':
        print('CPU VENCEU. --> Tesoura corta papel. O usuário jogou {} e o CPU jogou {}'.format(opcaoUser, opcaoCPU))
elif opcaoUser == 'Tesoura':
    if opcaoCPU == 'Pedra':
        print('CPU VENCEU. --> Pedra quebra tesoura. O usuário jogou {} e o CPU jogou {}'.format(opcaoUser, opcaoCPU))
    elif opcaoCPU == 'Papel':
        print('USUÁRIO VENCEU. --> Tesoura corta papel. O usuário jogou {} e o CPU jogou {}'.format(opcaoUser, opcaoCPU))
    elif opcaoCPU == 'Tesoura':
        print('EMPATE. O usuário jogou {} e o CPU jogou {}'.format(opcaoUser, opcaoCPU)) 
else:
        print('Jogada Inválida')  
