print('almoço do arthurzao')
preco_quilo = float(input('informe um valor cobrado por quilo!'))
peso_prato = float(input('informe o peso do prato do cliente(em kg)'))
preco_prato = preco_quilo * peso_prato
print(f'O valor do prato é R${preco_prato:.2f}')
if peso_prato  >1:
  print ('Como o peso do prato do cliente ultrapassou 1 kg, ele deve pagar apenas o valor fixo de R$80,00')