import csv
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime

def lire_csv(file):
    data = []
    with open(file, 'r') as file:
        reader = csv.DictReader(file, delimiter=';')
        for row in reader:
            data.append(row)
    return data


def extraire_donnees(dossier):
    resultats = []
    for fichier in Path(dossier).glob('*.csv'):
        for ligne in lire_csv(fichier):
            resultats.append({
                'DEPARTEMENT': ligne['NUM_POSTE'][:2],
                'NUM_POSTE': ligne['NUM_POSTE'],
                'NOM_COMMUNE': ligne['NOM_USUEL'],
                'AAAAMMJJ': ligne['AAAAMMJJ'],
                'TX': ligne['TX'],
            })
    return resultats

data = extraire_donnees('data')
for i in range(len(data)):
    print(data[i])
