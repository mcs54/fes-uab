###
# EXERCICIS (excepcions)
# Tots els textos d'entrada es proporcionen per evitar entrada interactiva.
###

import math

# Exercici 1 - Bàsic. Conversió segura de tensions
# Per a cada text de tensions, intenta convertir-lo amb float.
# Captura ValueError i mostra 'Tensió incorrecta' en aquest cas.
# Utilitza else per mostrar la conversió quan sigui correcta.
# Sortida esperada, una línia per entrada: 3.3 / Tensió incorrecta / 0.0.
# Cas límit: '0' és una mesura vàlida.
# TODO: escriu el bucle i el tractament de ValueError.

tensions = ["3.3", "avaria", "0"]

for tensio in tensions:
    try:
        valor = float(tensio)
    except ValueError:
        print('Tensio incorrecta')
    else:
        print(tensio)

# Exercici 2 - Bàsic. Humitat amb contracte
# Defineix validar_humitat(text) que retorni un float finit dins [0, 100].
# Genera ValueError per a text no numèric, valors no finits o fora de rang.
# Utilitza math.isfinite després de convertir el text.
# Entrades: '0', '100', '45.5', '-1', '101', 'nan', 'inf', 'error'.
# Retorns esperats per a les tres primeres: 0.0, 100.0 i 45.5.
# La resta han de produir ValueError, gestionat en les demostracions.
entrades_humitat = ["0", "100", "45.5", "-1", "101", "nan", "inf", "error"]
# TODO: defineix la funció i mostra resultats o un missatge de rebuig.

def validar_humitat(text) -> float:
    valor = float(text)
    if not math.isfinite(valor):
        raise ValueError("No s'accepten valors no finits")
    elif valor not in [0,100]:
        raise ValueError('Valor fora de rang')
    return valor

for text in entrades_humitat:
    try:
        humitat = validar_humitat(text)
    except ValueError as error:
        print(f'Rebutjat: {error}')
    else:
        print(f'Acceptat: {humitat}')

# Exercici 3 - Intermedi. Fitxer absent i finalització
# Dins de TemporaryDirectory crea només una ruta a 'absent.txt' amb Path.
# Intenta obrir-la en mode lectura, amb encoding='utf-8'.
# Captura FileNotFoundError i mostra 'Fitxer absent'.
# Utilitza finally per mostrar 'Intent acabat' tant si hi ha error com si no.
# Sortida esperada: Fitxer absent / Intent acabat.

# Segona prova: crea un fitxer temporal que contingui 'T1=21.5' i repeteix.
# Sortida esperada: T1=21.5 / Intent acabat.
# Mantén tots els fitxers dins de la carpeta temporal.
# TODO: importa Path i TemporaryDirectory i prova els dos camins.

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as tmpdir:
    ruta = Path(tmpdir) / 'absent.txt'
    try:
        with open(ruta, encoding='utf-8') as fitxer:
            print(fitxer.read())
    except FileNotFoundError:
        print('Fitxer absent')
    finally:
        print('Intent acabat')

    ruta2 = Path(tmpdir) / 'present.txt'
    ruta2.write_text('T1=21.5', encoding='utf-8')

    try:
        with open(ruta2, encoding='utf-8') as fitxer:
            print(fitxer.read())
    except FileNotFoundError:
        print('Fitxer absent')
    finally:
        print('Intent acabat')
