"""Lettura di un file txt"""

try:
    with open("note.txt","r",encoding="utf-8") as file:
        contenuto = file.read()
        print(contenuto)
except FileNotFoundError:
    print("errore, il file non e stato trovato.")
except Exception as e:
    print(f"Errore imprevisto: {e}")




"""Lettura di un file csv"""

import csv

with open('file.csv', newline='') as csvfile:
    lettura = csv.reader(csvfile, delimiter=' ', quotechar='|')
    next(lettura)
    for row in lettura:
        print(', '.join(row))


""" Trasformazione di un csv in dict """

import csv


with open('file.csv', newline='') as csvfile:
    lettura = csv.reader(csvfile, delimiter=',')
    intest = next(lettura)
    dictcsv={}
    for y in lettura:
        for x in range(len(intest)):
            dictcsv[intest[x]] = y[x]
        print(dictcsv)        