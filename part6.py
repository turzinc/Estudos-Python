#uma Loja oferece pagamentos por boleto e por cartão de credito. Se for por boleto o cliente ganha 5% de desconto sobre o valor da compra, se for por cartao de crédito poderá parcelar em até 12x.
print('salão do turzin')
total_compra = float(input('por favor, informe o valor da compra do cliente'))
forma_pagamento = int(input('selecione a forma de pagamento: 1 - Boleto 2 - cartão '))
if forma_pagamento == 1:

   #desconto
 total_compra_desconto = total_compra * 0.95
print(f'o total da compra de R${total_compra:.2f}sofreu um desconto pelo pagamento em boleto. O cliente deverá pagar R$: {total_compra_desconto:.2f}.')
""" else """  
 #parcelamento 
parcelas = int(input('informe o numero de parcelas'))
valor_parcela = total_compra / parcelas
print(f'O total  da compra Foi R$: {total_compra:.2f} será pago em {parcelas} parcelas de R$:{valor_parcela:.2f}.') 