###
# EXERCICIS - Fitxers TXT
# Treballa amb rutes rebudes per paràmetre i encoding="utf-8".
# Fes les proves dins de TemporaryDirectory per conservar les dades existents.
###

# Exercici 1 - Bàsic - Desar un missatge
# Implementa desar_missatge(ruta, missatge) i llegir_missatge(ruta).
# Escriu tot el missatge amb mode w i recupera'l amb read().
# Entrada de prova, "Sensor de tensió actiu\n".
# llegir_missatge ha de retornar el mateix text amb el salt final.
# Cas límit, el missatge "" es recupera com "".
from multiprocessing import Value
from pathlib import Path
from tempfile import TemporaryDirectory

missatge_inicial = "Sensor de tensió actiu\n"

def desar_missatge(ruta, missatge):
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(missatge)

def llegir_missatge(ruta) -> str:
    with open(ruta, 'r', encoding='utf-8') as f:
        text = f.read()
    return text

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / 'missatge.txt'
    desar_missatge(ruta, missatge_inicial)
    print(llegir_missatge(ruta))

# Exercici 2 - Bàsic - Comptar lectures
# Implementa comptar_lectures(ruta). Compta les línies que no queden buides
# després d'aplicar strip(), sense convertir-les a nombres.
# Contingut inicial, "20.0\n\n21.5\n   \n". Resultat esperat, 2.
# Un fitxer buit ha de donar 0. Si falta, propaga FileNotFoundError.
contingut_registre = "20.0\n\n21.5\n   \n"

def comptar_lectures(ruta):
    comptador = 0
    with open(ruta, 'r', encoding='utf-8') as f:
        for linia in f:
            if linia.strip():
                comptador += 1
    return comptador

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / 'dades.txt'
    desar_missatge(ruta, contingut_registre)
    print(comptar_lectures(ruta))

# Exercici 3 - Intermedi - Recuperar valors vàlids
# Implementa llegir_valides(ruta). Converteix cada línia no buida amb float.
# Si una línia genera ValueError, ignora-la i continua amb la següent.
# El contracte d'aquest exercici només inclou decimals finits o text invàlid.
# Entrada, "20.0\nerror\n\n22.0\n". Sortida, [20.0, 22.0].
# Cas límit, totes les línies invàlides o buides han de retornar [].
contingut_amb_error = "20.0\nerror\n\n22.0\n"

def llegir_valides(ruta) -> list:
    valides = []
    with open(ruta, 'r', encoding='utf-8') as f:
        for linia in f:
            try:
                valides.append(float(linia))
            except ValueError:
                continue
    return valides

with TemporaryDirectory() as tmpdir:
    ruta = Path(tmpdir) / 'valors.txt'
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(contingut_amb_error)
    print(llegir_valides(ruta))

# Exercici 5 - Intermedi - Filtrar temperatures
# Implementa filtrar_temperatures(ruta_origen, ruta_desti, llindar).
# Llegeix les temperatures de ruta_origen i desa a ruta_desti només les que
# siguin iguals o superiors al llindar, una per línia i amb un decimal.
# Entrada, "18.5\n25.7\n27.3\n20.5\n" i llindar 25.0.
# La lectura del fitxer de destí ha de donar [25.7, 27.3].
# Si cap temperatura supera el llindar, el fitxer de destí ha d'existir buit.
temperatures_per_filtrar = "18.5\n25.7\n27.3\n20.5\n"
llindar_temperatures = 25.0

def filtrar_temperatures(ruta_origen, ruta_desti, llindar):
    with open(ruta_origen, 'r', encoding='utf-8') as f:
        for linia in f:
            try:
                valor = float(linia)
                if valor >= llindar:
                    with open(ruta_desti, 'w', encoding='utf-8') as f:
                        f.write(str(valor))
            except ValueError:
                continue

with TemporaryDirectory() as carpeta:
    ruta_origen = Path(carpeta) / 'origen.txt'
    ruta_desti = Path(carpeta) / 'desti.txt'

    with open(ruta_origen, 'w', encoding='utf-8') as f:
        f.write(temperatures_per_filtrar)
    print(filtrar_temperatures(ruta_origen, ruta_desti, llindar_temperatures))

# Exercici 6 - Intermedi - Crear un resum d'un fitxer
# Implementa crear_resum(ruta_origen, ruta_resum).
# Llegeix temperatures i escriu un resum amb aquest format exacte:
# "Nombre de lectures: 4\nMínima: 18.5 °C\nMàxima: 27.3 °C\nMitjana: 23.0 °C\n"
# Entrada, "18.5\n25.7\n27.3\n20.5\n". Arrodoneix la mitjana a un decimal.
# El fitxer buit ha de produir només:
# "Nombre de lectures: 0\nNo hi ha dades per resumir.\n"

entrada = "18.5\n25.7\n27.3\n20.5\n"

def crear_resum(ruta_origen, ruta_resum):
    with open(ruta_origen, 'r', encoding='utf-8') as f:
        valors = []
        cont = 0
        suma = 0
        for linia in f:
            cont += 1
            suma += float(linia)
            valors.append(float(linia))

    with open(ruta_resum, 'w', encoding='utf-8') as f:
        if valors:
            avg = suma / cont
            f.write(f'Nombre de lectures: {cont}\nMinima: {min(valors)}\nMaxima: {max(valors)}\nMitjana: {avg}')
        else:
            f.write('Nombre de lectures: 0\nNo hi ha dades per resumir.\n')

with TemporaryDirectory() as carpeta:
    ruta_origen = Path(carpeta) / 'temperatures.txt'
    ruta_desti = Path(carpeta) / 'temperatures_resum.txt'
    with open(ruta_origen, 'w', encoding='utf-8') as f:
        f.write(entrada)
    crear_resum(ruta_origen, ruta_desti)
    with open(ruta_desti, 'r', encoding='utf-8') as f:
        print(f.read())
