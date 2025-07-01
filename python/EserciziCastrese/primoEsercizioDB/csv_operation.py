import csv

class Csv1Extract:
    percorso = 'python/EserciziCastrese/primoEsercizioDB/csv/persone.csv'
    delimitatore = ','

    def __init__(self):
        pass

    def read_csv(self):
        try:
            with open(self.percorso, 'r') as csvfile:
                lecture = csv.reader(csvfile, delimiter = self.delimitatore)
                next(lecture)
                dati = [x for x in lecture]
                return dati
        except FileNotFoundError:
            print("errore, il file non e stato trovato.")
        except Exception as e:
            print(f"Errore imprevisto: {e}")

class Csv2Extract(Csv1Extract):
    percorso =  'python/EserciziCastrese/primoEsercizioDB/csv/cani.csv' 
    delimitatore = '|'


class Csv3Extract(Csv1Extract):
    percorso =  'python/EserciziCastrese/primoEsercizioDB/csv/automobili.csv' 
    delimitatore = ';'
