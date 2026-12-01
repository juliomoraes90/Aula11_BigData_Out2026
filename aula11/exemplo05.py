print('\nMédia de Produção por Funcionários')
print(40*"=")

try:
    total_produtos = float(input('\nVendidos: '))
    vendedores = int(input('Qtd de vendedores: '))
    media = total_produtos / vendedores

except Exception as e:
    print(f'\nFalha na Matrix!!! \n{e}')
    print(40*"=")

else:
    print(f'\nMédia: {media}')
    print(40*"=")

finally:
    print('\nOperação finalizada')

print('\nPrograma encerrado')
print(40*"=")
print(40*"=")