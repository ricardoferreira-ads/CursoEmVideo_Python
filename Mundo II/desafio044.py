"""Elabore um programa que calcule o valor a ser pago por um produto considerando o seu preço normal e condiçoes de pagamento:

- À vista dinheiro/cheque: 10% de desconto
- À vista cartão: 5% de desconto
- em até 2x no cartão: preço normal
- 3x ou mais no cartão: 20% de juros
"""
valor = float(input('Valor do produto: '))
texto = """Escolha a condição de pagamento: 

1 - À vista dinheiro/cheque: 10% de desconto
2 - À vista cartão: 5% de desconto
3 - em até 2x no cartão: preço normal
4 - 3x ou mais no cartão: 20% de juros
"""
print(texto)
CondPagamento = int(input('Condição de pagamento: '))
vlrPagar = float 
if CondPagamento == 1:
    vlrPagar = valor - (valor * 0.10)
    print(f'À vista dinheiro/cheque --> DESCONTO 10% : {vlrPagar:.2f}')
elif CondPagamento == 2:
    vlrPagar = valor - (valor * 0.05)
    print(f'À vista cartão --> DESCONTO 5%: {vlrPagar:.2f}')
elif CondPagamento == 3:
    vlrPagar = valor
    print(f'2x no cartão --> PREÇO NORMAL: {vlrPagar:.2f}')
    print(f'O valor da parcela será de 2x {(vlrPagar / 2):.2f}')
elif CondPagamento == 4:
    vlrPagar = valor + (valor * 0.20)
    print(f'3x ou mais no cartão --> 20% de juros: {vlrPagar:.2f}')
    qParcelas = int(input('Insira quantas vezes: '))
    print(f'O valor de sua parcela será: {(vlrPagar / qParcelas):.2f}')
