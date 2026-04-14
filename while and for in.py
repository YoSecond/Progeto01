# cauculadora usando while e break
# multiplicação, divisão, adição, e subtração
# while True:
#     oper = input('digite a operação (1/soma)-(2/subtração)-(3/multiplicação)-(4/divisão)-(0/sair): ')
#     if oper == '0':
#         break
#     num1 = float(input('digite o primeiro valor: '))
#     num2 = float(input('digite o segundo valor: '))
#     resultado = 0
#     if oper == '1':
#         resultado = num1 + num2
#         print(f'o resultado foi: {resultado}')
#     elif oper == '2':
#         resultado = num1 - num2
#         print(f'o resultado foi: {resultado}')
#     elif oper == '3':
#         resultado = num1 * num2
#         print(f'o resultado foi: {resultado}')
#     elif oper == '4':
#         resultado = num1 / num2
#         print(f'o resultado foi: {resultado:.2f}')
#     continuar = int(input('deseja continuar? (0 = não) (1 = sim): '))
#     while continuar == 0:
#       break

                 
#faça uma conta bancaria com as operações
#consultar saldo, sacar, depositar, extrato e emprestimo KKKKKKKK
#so saca se tiver saldo
#so deposita se o valor for positivo
#o extrato deve mostrar em textos as entradas e saidas...        

esc = 0
sald = 0
sac = 0
dep = 0
ext = 0
emp = 1000
while True:
    print('''             CATOLIC BANK
======digite a operação desejada====
        1 - ver saldo
        2 - sacar
        3 - depositar
        4 - extrato bancario
        5 - emprestimo
        0 - sair
===================================''')
    esc = int(input('escolha: '))
    if esc == 0:
     break
    elif esc == 1:
       print(f'seu saldo atual é de {sald}')
    elif esc == 2:
       sac = float(input('digite o valor desejado pra saque: '))
       sac = sald - sac
       if sac > sald:
          sald = sald
          print('valor invalido tente novamete')
    elif esc == 3:
       dep = float(input('digite o valor desejado para depositar: '))
       if dep < 0:
          print('valor invalido, tente novamente!')
       else:
        sald = sald + dep
    elif esc == 4:
        ext = print(f'''====EXTRATO====
SALDO = {sald}
SAQUES = VALOR SACADO = {sac}
DEPOSITOS = VALORES DEPOSITADOS = {dep}
                ''')   
    elif esc == 5:
       chose = input('o banco disponibilizou 1000 R$ de emptrestimo para sua conta, deseja realizar sim ou não?: ').upper()
       if chose == 'SIM':
          sald = sald - emp
          print(f'seu saldo atual é de {sald}')
       elif chose == 'NÃO':
          sald = sald
          print('ok, obrigado por analizar a proposta!')
print('obrigado por escolher o Catolic Bank!')









#sistema de gestão agropecuaria
