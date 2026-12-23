"""Refaça o DESAFIO 035 dos triangulos, acrescentando o recurso de mostrar que o triangulo será formado:

-Equilatero: todos os lados iguais
-Isósceles: dois lados iguais
-Escaleno: todos os lados diferentes

"""

l1 = int(input('Insira o primeiro lado: '))
l2 = int(input('insira o segundo lado: '))
l3 = int(input('insira o segundo lado: '))

if l1 < l2 + l3 and l2 < l1 + l3 and l3 < l1 + l2:
    print('Os valores dos lados acima podem formar um tiangulo ',end='')
    if l1 == l2 and l2 == l3:
        #if l1 == l2 == l3
        print('EQUILATERO')
    elif l1 != l2 and l2 != l3 and l3 != l1:
        #if l1 =! l2 != l3 != l1
        print('ESCALENO')
    else:
        print('ISOSCELES')
else:
    print('Os valores dos lados acima não podem formar um tiangulo')