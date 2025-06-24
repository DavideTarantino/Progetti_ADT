"""Lettura di un file txt"""

""" try:
    with open("note.txt","r",encoding="utf-8") as file:
        contenuto = file.read()
        print(contenuto)
except FileNotFoundError:
    print("errore, il file non e stato trovato.")
except Exception as e:
    print(f"Errore imprevisto: {e}")
 """



"""Lettura di un file csv"""

""" import csv

with open('file.csv', newline='') as csvfile:
    lettura = csv.reader(csvfile, delimiter=' ', quotechar='|')
    next(lettura)
    for row in lettura:
        print(', '.join(row)) """


""" Trasformazione di un csv in dict """

 
""" with open('file.csv', newline='') as csvfile:
    lettura = csv.reader(csvfile, delimiter=',')
    intest = next(lettura)
    dictcsv={}
    for y in lettura:
        for x in range(len(intest)):
            dictcsv[intest[x]] = y[x] 
        print(dictcsv)

aggiunta di dati di un altro dizionario         

data = {'Nome': 'dr', 'Cognome': 'fr', 'Eta': '34'} """


"""
with open('file.csv', 'a', newline='') as csvfile2:
    writer = csv.DictWriter(csvfile2, fieldnames = intest)
    writer.writerow(data) """

""" with open('file.csv', 'a', newline='') as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow([data[x] for x in intest]) """


""" Trasformazione del file csv in file excel """

import csv
import openpyxl

wb = openpyxl.Workbook()
ws = wb.active

with open('file.csv') as f:
  reader = csv.reader(f, delimiter=',')

  for row_index, row in enumerate(reader, start=1):
    for column_index, cell_value in enumerate(row, start=1):
      ws.cell(row=row_index, column=column_index).value=cell_value

wb.save('file.xlsx')


import xlsxwriter
workbook = xlsxwriter.Workbook('file.xlsx')
worksheet = workbook.add_worksheet()

worksheet._write_cell(a,12,'Ciao')
worksheet._write_cell(b,12,'Cia')
worksheet._write_cell(c,12,'22')

        