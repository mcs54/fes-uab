###
# EXERCICIS - CSV
# Utilitza csv, UTF-8, newline="" i una carpeta temporal per a les proves.
###

import csv
from pathlib import Path
from tempfile import TemporaryDirectory

# Exercici 1 - Bàsic - Taula de tensions
# Implementa desar_tensions(ruta, tensions) amb csv.writer.
# Escriu la capçalera ["sensor", "volts"] i les files rebudes.
# Amb les dades següents, csv.reader ha de recuperar
# [["sensor", "volts"], ["V1", "3.3"], ["V2", "5.0"]].
# Una llista buida ha de produir només la capçalera.
tensions = [("V1", 3.3), ("V2", 5.0)]

def desar_tensions(ruta, tensions):
    with open(ruta, 'w', encoding='utf-8', newline='') as f:
        escriptor = csv.writer(f)
        escriptor.writerow(['sensor', 'valor'])
        escriptor.writerow(tensions)

with TemporaryDirectory() as carpeta:
    dir = Path(carpeta) / 'taula_de_tensions.csv'
    desar_tensions(dir, tensions)
    with open(dir, 'r', encoding='utf-8') as f:
        print(f.read())

# Exercici 2 - Bàsic - Selecció per llindar
# Implementa sensors_en_alerta(ruta, llindar) amb csv.DictReader.
# El CSV d'entrada té la capçalera sensor,valor,unitat i valors finits vàlids.
# Retorna els noms amb valor >= llindar, conservant l'ordre del fitxer.
# Amb les lectures següents i llindar 25.0 s'espera ["T2", "T3"].
# Amb només capçalera s'espera []. El valor igual al llindar s'inclou.
llindar = 25.0
lectures = [
    {"sensor": "T1", "valor": 20.0, "unitat": "°C"},
    {"sensor": "T2", "valor": 25.0, "unitat": "°C"},
    {"sensor": "T3", "valor": 26.0, "unitat": "°C"},
]

def sensors_en_alerta(ruta, llindar):
    en_alerta = []
    with open(ruta, 'r', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        for fila in reader:
            if float(fila['valor']) >= llindar:
                en_alerta.append(fila['sensor'])
    return en_alerta

with TemporaryDirectory() as tmp_dir:
    ruta = Path(tmp_dir) / 'seleccio_per_llindar.csv'
    with open(ruta, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['sensor', 'valor', 'unitat'])
        writer.writeheader()
        writer.writerows(lectures)
    print(sensors_en_alerta(ruta, llindar))

# Exercici 3 - Intermedi - Anada i tornada
# Implementa desar_lectures(ruta, lectures) i recuperar_lectures(ruta).
# Fes servir DictWriter/DictReader i la capçalera sensor,valor,unitat.
# Les entrades són diccionaris vàlids i els valors recuperats han de ser float.
# La llista següent s'ha de recuperar igual, incloent-hi la coma del nom.
# Una llista buida s'ha de recuperar com [], amb capçalera al fitxer.
lectures_amb_coma = [
    {"sensor": "Sala, nord", "valor": 19.5, "unitat": "°C"},
]

def desar_lectures(ruta, lectures):
    with open(ruta, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['sensor', 'valor', 'unitat'])
        writer.writeheader()
        writer.writerows(lectures)

def recuperar_lectures(ruta) -> list:
    recuperades = []
    with open(ruta, 'r', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)

        for linia in reader:
            try:
                linia['valor'] = float(linia['valor'])
                recuperades.append(linia)
            except ValueError:
                continue
    return recuperades

with TemporaryDirectory() as tmp_dir:
    ruta = Path(tmp_dir) / 'anada_i_tornada.csv'
    desar_lectures(ruta, lectures_amb_coma)
    print(recuperar_lectures(ruta))
