# print('\nMédia de Produção por Funcionários')
# print(40*"=")

# try:
#     total_produtos = float(input('\nVendidos: '))
#     vendedores = int(input('Qtd de vendedores: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except ValueError:
#     print('\nOcorreu um erro. Insira apenas valores numéricos.')
#     print(40*"=")

# ================================================================================

# print('\nMédia de Produção por Funcionários')
# print(40*"=")

# try:
#     total_produtos = float(input('\nVendidos: '))
#     vendedores = int(input('Qtd de vendedores: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except ValueError:
#     print('\nOcorreu um erro. Insira apenas valores numéricos.')
#     print(40*"=")

# except ZeroDivisionError:
#     print('\nOcorreu um erro. O número de vendedores não pode ser zero.')
#     print(40*"=")

# ================================================================================

# print('\nMédia de Produção por Funcionários')
# print(40*"=")

# try:
#     total_produtos = float(input('\nVendidos: '))
#     vendedores = int(input('Qtd de vendedores: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except (ValueError, ZeroDivisionError):
#     print('\nNão digite letras e nem Zero para Vendedores')
#     print(40*"=")

# ================================================================================

print('\nMédia de Produção por Funcionários')
print(40*"=")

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