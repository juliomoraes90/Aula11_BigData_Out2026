# Executar por 3 vezes

print('\nMédia de Produção por Funcionários')
print(40*"=")

for i in range(3):
    try:
        total_produtos = float(input('\nVendidos: '))
        vendedores = int(input('Qtd de vendedores: '))

        media = total_produtos / vendedores
        print(f'Média: {media}')

    except (ValueError, ZeroDivisionError):
        print('\nNão digite letras e nem Zero para Vendedores')
        print(40*"=")

    except KeyboardInterrupt:
        print('\nPrograma encerrado pelo usuário')
        print(40*"=")