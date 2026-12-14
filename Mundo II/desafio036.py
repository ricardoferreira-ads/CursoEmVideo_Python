'''Escreva um programa para aprovar empréstimo bancário para a compra de uma casa. O programa vai perguntar o valor da casa, o salário do comprador e em quantos anos ele vai pagar. 
Calule o valor da prestação mensal, sabendo que ele não pode exceder 30% do salario ou então o emprestimo será negado'''

vImovel = float(input("Qual o valor do imóvel pretendido? "))
salario = float(input("Informe o seu salario: "))
anos = int(input("Quantos anos pretende pagar? "))

valParcelaUsuario = salario * (30/100)
tempo = anos * 12
vlrImovel = vImovel / tempo

if vlrImovel >= valParcelaUsuario:
    print("""Desculpa. Não podemos conceder o empréstimo.
O valor da parcela será de R${:.2f} e excede o valor de 30% do seu salário mensal.
""".format(vlrImovel))
else:
    print("""Parabéns. Seu imprestimo foi aprovado. "
O valor da parcela será de R${:.2f} ao longo de {} meses.
""".format(vlrImovel, tempo))

