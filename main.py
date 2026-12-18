import csv
import matplotlib.pyplot as plt


data = []
with open(file_path, 'r') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        data.append(row)


lire_csv('temperature-quotidienne-departementale.csv')