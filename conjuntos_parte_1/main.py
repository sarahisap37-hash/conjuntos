# CASO : detectar CPF duplicado em cadastro
cpfs = ['123.456.789-00', '987.654.321-00', '123.456.789-00', '111.222.333-44']
unicos = set(cpfs)
duplicados = len(cpfs) - len(unicos)
print(f'Total cadastrado: {len(cpfs)}')
print(f'Total únicos: {len(unicos)}')
print(f'Total duplicados: {duplicados}')

"""CASO 2: coordenadas GPS -
tupla garante que ninguém muda a posição"""  
lat, lon = SENAI_SIG
print(f'Senai está em: {lat}, {lon}')


# CASO 3: Função que retorna múltiplos valores
def estatisticas(notas): 
# Retorna a média, maior e menor nota como tupla
    return sum(notas)/len(notas), max(notas), min(notas)

media, maior, menor = estatisticas([8.3, 9.4, 7.6, 10, 6.7])
print(f  )

