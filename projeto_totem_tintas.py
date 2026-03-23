#############################################################################
#        Faça um programa que leia a largura de uma parede em metros.       #
#     Calcule a sua area e a quantidade de tinta necessaria para pinta-la   #
#          sabendo que cada litro de tinta. rende uma area de 2m.           #
#                opcional: estilize em terminal de forma livre.             #
#############################################################################

#RECEPÇÃO DO CLIENTE
nome_cliente = input('\nBem vindo(a) ao TOTEM DE AUTOATENDIMENTO da Rio Claro Tintas.\n Como posso te chamar: ')
print(f'\nOlá {nome_cliente}, é um prazer lhe receber em nossa loja! \nInforme as métricas abaixo: \n')

#COLETA DE INFORMAÇÕES
larg = float(input('Largura da Parede: '))
alt = float(input('Altura da Parede: '))
area = larg * alt
print(f'\nSua parede tem a dimensão de {larg}x{alt} e sua area é de {area}\n')
tinta = area / 2 
print(f'Para pintar essa parede você precisará de {tinta:.1f}l de tinta.\nPor ter consultado conosco você acabou de ganhar 15% desconto!\n ')

#PROCESSO DE VENDA
compra = input(f'\n\n{nome_cliente}, Você gostaria de comprar a quantidade de {tinta:.0f}l de tinta? \n[1] - Sim\n[2] - Não\nEscolha uma opção: ')

if compra == '1':
    print('\n======= Colocando seu pedido no carrinho...======= \n=======Iniciando processo de pagamento.......... =======')
else:
    print('\nObrigado por consultar conosco. \n\n=======Rio Claro Tintas, Pintando um lindo futuro=======\n')
    exit()

forma_de_pagamento = input('\nInforme a forma de pagamento\n' \
' [1] - Pix\n ' \
'[2] - Débito/Crédito\n' \
'\nEscolha sua forma de pagamento: ')

if forma_de_pagamento == '1':
    print('Leia o QR CODE ABAIXO' \
    '\n█████████████████████████████████\n' \
    '█████████████████████████████████\n' \
    '██      ██      ██  ██      ██\n' \
    '██  ██  ██  ██  ██      ██  ██\n' \
    '██      ██      ██  ██      ██\n' \
    '█████████████████████████████████\n' \
    '█████████████████████████████████\n' \
    '██  ██      ██          ██      ██\n' \
    '██      ██  ██  ██  ██      ██  ██\n' \
    '██  ██████  ██      ██  ██      ██\n' \
    '█████████████████████████████████\n' \
    '█████████████████████████████████\n' \
    '██      ██  ██      ██      ██\n' \
    '██  ██  ██      ██  ██  ██  ██\n' \
    '██      ██  ██      ██      ██\n' \
    '█████████████████████████████████\n' \
    '█████████████████████████████████\n\n')
elif forma_de_pagamento == '2':
    print('\nInsira o cartão e siga as orientações na maquina ao lado >>>>>>>>\n ======= OBRIGADO POR USAR O TOTEM RIO CLARO TINTAS!\n\n=======Rio Claro Tintas, Pintando um lindo futuro=======\n')
    exit()
else:
    print('Opção inválida! tente novamente.')
    exit()

print('\n=========PAGAMENTO APROVADO=========\n \nSua senha é 12.\n\nDirija-se ao balcão e apresente sua senha para escolher a cor da sua tinta.\n ======= OBRIGADO POR USAR O TOTEM RIO CLARO TINTAS!\n\n=======Rio Claro Tintas, Pintando um lindo futuro=======\n')