import sqlite3
import csv_operation
import json

class CreateTable:
    def __init__(self):
        pass

    def create(self):
        sqliteConnection = sqlite3.connect('sql.db')
        cursor = sqliteConnection.cursor()
        cursor.execute('''create table persone(id int, nome varchar(255), cognome varchar(255), primary key (id));''')
        cursor.execute('''create table cani (id int, razza varchar(255), eta int, id_padrone int, primary key (id), foreign key (id_padrone) references persone(id));''')
        cursor.execute('''create table automobili (id int, marca varchar(255), modello varchar(255), anno int, carburante varchar(255), id_proprietario int, primary key (id), foreign key (id_proprietario) references persone(id));''')
        sqliteConnection.commit()
        cursor.close()

class InsertValues:
    def __init__(self):
        pass

    def insert(self):
        c = csv_operation
        sqliteConnection = sqlite3.connect('sql.db')
        cursor = sqliteConnection.cursor()
        cursor.executemany("insert into persone (id, nome, cognome) VALUES (?,?,?);", c.Csv1Extract().read_csv())
        cursor.executemany("insert into cani (id, razza, eta, id_padrone) VALUES (?,?,?,?);", c.Csv2Extract().read_csv())
        cursor.executemany("insert into automobili (id, marca, modello, anno, carburante, id_proprietario) VALUES (?,?,?,?,?,?);", c.Csv3Extract().read_csv())
        sqliteConnection.commit()
        cursor.close() 

class CountValues:
    def __init__(self):
        pass

    def count(self):
        sqliteConnection = sqlite3.connect('sql.db')
        cursor = sqliteConnection.cursor()
        cursor.execute('select count(id) from persone')
        risultato_persone = cursor.fetchone()[0]
        cursor.execute('select count(id) from cani')  
        risultato_cani = cursor.fetchone()[0]
        cursor.execute('select count(id) from automobili') 
        risultato_automobili = cursor.fetchone()[0]       
        sqliteConnection.commit()
        cursor.close()
        return{
            "persone": risultato_persone,
            "cani": risultato_cani,
            "automobili": risultato_automobili
        }
    

class JsonConvert:
    def __init__(self):
        pass

    def to_json(self):
        c = CountValues()
        risultati = c.count()
        risultati = json.dumps(risultati)
        with open("python/EserciziCastrese/primoEsercizioDB/output.json", "w") as outfile:
            outfile.write(risultati)
        



