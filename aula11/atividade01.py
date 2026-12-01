
saldo = 1000
saque_minimo = 10

try:
    saque = float(input('Valor que deseja sacar R$: '))
    
except ValueError:
    print('\nCaracter inválido. Insira somente valores numericos')

except KeyboardInterrupt:
    print('\nOperação cancelada pelo usuário')

else:
    if saque < saque_minimo:
        print(f'\nO valor mínimo para saque é de R${saque_minimo}.')
    elif saque > saldo:
        print(f'\nSaldo de {saldo} é insuficiente para a operação.')
    else:
        print(f'\nSaque de R${saque:.2f} realizado com sucesso')
        saldo = saldo - saque
        print(f'\nSaldo atualizado: R${saldo}')

finally:
    print('\nOperação finalizada')