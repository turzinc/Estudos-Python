print('cadastro de doadores de Sangue')
nome = input ('olá, Digite o Seu Nome: ')
Peso = float(input('seu peso em kg:'))
Altura = int(input('E a Sua Altura em cm:'))
ano_nascimento = int(input ('para finalizar, o ano de nascimento:' ))
Idade = 2026 - ano_nascimento
tem_peso_minimo = Peso > 50
tem_idade_minima = Idade >= 16
Texto_saida = f"\tNOME {nome}\n\tPESO: {Peso} kg\n\tAltura: {Altura} cm\n\tIdade: {Idade}\n\tTem Peso Minimo Para Doar: {tem_peso_minimo}\n\tTem Idade Minima Para Doar: {tem_idade_minima}"
print (Texto_saida)


