###
# EXERCICIS (Tuples)
###

# Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.

ciutats = ("Barcelona", "Tokyo", "Madrid", "Lisboa", "Bilbao")
print(ciutats[1], ciutats[len(ciutats) - 1])

# Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.

nombres = (1, 2, 3, 3, 3, 4, 5)
print(nombres.count(3))

# Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.
tupla = (5, 4, 3, 2, 1, 0)

print(f'Desordenats: {tupla}')

def ordener(numeros: tuple) -> tuple:
    numeros_ordenats = tuple(sorted(numeros))
    return numeros_ordenats

print(f'Ordenats: {ordener(tupla)}')
