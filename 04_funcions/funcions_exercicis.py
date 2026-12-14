###
# EXERCICIS (funcions)
###

# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.

from operator import truediv


def saludar_a(nom, salutacio='Hola, com estas'):
    print(f'{salutacio} {nom}')

saludar_a('marti')

# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.

def es_parell(num):
    if num % 2 == 0:
        print('Es parell')
    else: print('No es parell')

es_parell(3)

# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.

def mitjana(numeros):
    sum = 0
    i = 0
    while i < len(numeros):
        sum += numeros[i]
        i += 1
    avg = sum / len(numeros)
    return avg

llista = [1,2,3,4]
print(f'{mitjana(llista)}')

# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.

def sumar_tot(*args):
    sum = 0
    for i in args:
        sum += i
    return sum

print(f'{sumar_tot(1,2,3,4)}')


# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().

def taula_multiplicar(numero, limit = 10):
    i = 1
    while i < limit + 1:
        result = numero * i
        print(f'{numero} * {i} = {result}')
        i += 1

taula_multiplicar(2)

# Exercici 6: Informació amb **kwargs
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).

def mostrar_perfil(**kwargs):
    print(kwargs)

mostrar_perfil(nom = 'Marti', edat = 19, grau = 'GEST')

# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.

def factorial(num):
    factorial = 1
    while num > 0:
        factorial *= num
        num -= 1
    return factorial

print(factorial(5))

# Exercici 8: Comptar vocals
# Crea una funció comptar_vocals(text) que rebi una cadena de text i retorni quantes vocals
# (a, e, i, o, u) conté. Ha de funcionar tant amb majúscules com amb minúscules.

def comptar_vocals(text):
    vocals = ['a','e','i','o','u']
    cont = 0
    for lletra in text.lower():
        if lletra in vocals:
            cont += 1
    return cont

print(comptar_vocals('holA'))

# Exercici 9: Retorn múltiple (mínim i màxim)
# Crea una funció minim_i_maxim(numeros) que rebi una llista de números i retorni tant el valor
# mínim com el valor màxim alhora. Desempaqueta el resultat en dues variables.

def minim_i_maxim(numeros):
    max = numeros[0]
    min = numeros[0]
    i = 0
    while i < len(numeros):
        if numeros[i] > max:
            max = numeros[i]
        if numeros[i] < min:
            min = numeros[i]
        i += 1
    return min, max

llista = [1,-2,3,4,5]

minmax = minim_i_maxim(llista)
min = minmax[0]
max = minmax[1]

print(f'El minim es {min} i el maxim es {max}')

# Exercici 10: Palíndrom
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.

def es_palindrom(text: str):
    text_net = text.lower()
    return text_net == text_net[::-1]

print(es_palindrom('Anna'))
