numeros = {1, 2, 3, 2, 1}
print(numeros) # {1, 2, 3} duplicatas sumidas

# remover duplicatas de uma lista
lista = [1, 2, 2, 3, 3, 1]
print(list(set(lista))) # [1, 2, 3] duplicatas sumidas

# Operações 
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a | b) # união {1, 2, 3, 4, 5, 6}
print(a & b) # interseção {3, 4}
print(a - b) # diferença (o que tem em a e não tem em b) {1, 2}
print(b ^ a) # diferença simétrica {1, 2, 5, 6}
