#Stampa tutti i nomi degli studenti iscritti.
studenti = {
    "Anna": {"eta": 22, "corso": "Informatica", "media": 28.5},
    "Marco": {"eta": 24, "corso": "Fisica", "media": 26.0},
    "Luca": {"eta": 21, "corso": "Matematica", "media": 29.2},
    "Giulia": {"eta": 23, "corso": "Chimica", "media": 27.0},
    "Elena": {"eta": 22, "corso": "Biologia", "media": 30.0},
}

print("ecco i nomi degli studenti: ", studenti.keys())
#Calcola l'età media degli studenti.

#in list comprension
mediaEta = sum([d["eta"] for d in studenti.values()])/len(studenti)
print("l'età media degli studenti è: ",mediaEta)

#in modalita normale
studentieta = []
for y in studenti.values():
    appoggio = y["eta"]
    studentieta.append(appoggio)

etamedia = sum(studentieta)/len(studenti)
print("l'età media degli studenti è: ",etamedia)




#3)Stampa il nome dello studente con la media più alta.
studenteMigliore = sorted([x["media"] for x in studenti.values()])
print("Lo studente con la media piu alta ha una media di: ",studenteMigliore[-1])




#4)Aggiungi un nuovo studente al dizionario:
dictAgg = {
    "Paolo": {"eta": 25, "corso": "Ingegneria", "media": 27.8}
} 
studenti.update(dictAgg)
print(studenti)




#5)Modifica il corso di Giulia in "Farmacia".
studenti["Giulia"]["corso"] = "Farmacia"
print(studenti)




#6)Rimuovi lo studente più giovane dal dizionario.
etaSorted = sorted([y["eta"] for y in studenti.values()])
for x in studenti:
    for y in studenti.values():
        if y.get("eta") == etaSorted[0]:
            del(x)

print(studenti)


"""
3)Stampa il nome dello studente con la media più alta.
4)Aggiungi un nuovo studente al dizionario: 
    "Paolo": {"età": 25, "corso": "Ingegneria", "media": 27.8}
5)Modifica il corso di Giulia in "Farmacia".
6)Rimuovi lo studente più giovane dal dizionario.
7)Crea una lista di tutti gli studenti con media maggiore o uguale a 28.
8)Ordina gli studenti per media (dal più alto al più basso) e stampali.
9)Conta quanti studenti sono iscritti a ogni corso (usa un dizionario di frequenze).
10)Scrivi una funzione che accetta questo dizionario e restituisce un nuovo dizionario con solo nomi e medie.
"""