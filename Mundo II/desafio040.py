"""Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma mensagem no final de acordo com a media atingida:

- Média abaixo de 5.0:  REPROVADO
- Média entre 5.0 e 6.9: RECUPERAÇÂO
- Média 7.0 ou superior: APROVADO
 """

nota1 = float(input("Insira a primeira nota: "))
nota2 = float(input("Insira a segunda nota: "))

media = (nota1 + nota2) /2

if media < 5.0 :
    print(f'Sua média abaixo é {media}:  REPROVADO')
elif (media >= 5 and media <= 6.9 ):
    print(f'Sua média é {media}: RECUPERAÇÃO')
else:
    print(f'Sua média é {media}:  APROVADO')

