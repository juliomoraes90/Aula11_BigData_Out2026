print('\nMédia de Produção por Funcionários')
print(40*"=")

for i in range(3):
    try:
        total_produtos = float(input('\nVendidos: '))
        vendedores = int(input('Qtd de vendedores: '))

        media = total_produtos / vendedores
        print(f'Média: {media}')

    except Exception as e:
        print(f'\nFalha na Matrix!!! \n{e}')
        print(40*"=")