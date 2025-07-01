studenti = {
    "Anna": {"eta": 22, "corso": "Informatica", "media": 28.5},
    "Marco": {"eta": 24, "corso": "Fisica", "media": 26.0},
    "Luca": {"eta": 21, "corso": "Matematica", "media": 29.2},
    "Giulia": {"eta": 23, "corso": "Chimica", "media": 27.0},
    "Elena": {"eta": 22, "corso": "Biologia", "media": 30.0},
}




#Stampa tutti i nomi degli studenti iscritti.
nomi_studenti = []
for x, y in studenti.items():
    nomi_studenti.append(x)
print(f'I nomi degli studenti sono: {nomi_studenti}')




#Calcola l'età media degli studenti.

#in list comprension
mediaEta = sum([d["eta"] for d in studenti.values()])/len(studenti)
print(f"L'età media degli studenti in list comprension è: {mediaEta}")

#in modalita normale
studentieta = []
for y in studenti.values():
    appoggio = y["eta"]
    studentieta.append(appoggio)

etamedia = sum(studentieta)/len(studenti)
print(f"L'età media degli studenti è: {etamedia}")




#3)Stampa il nome dello studente con la media più alta.
studenteMigliore = sorted([x["media"] for x in studenti.values()])
print(f'Lo studente con la media piu alta ha una media di: {studenteMigliore[-1]}')




#4)Aggiungi un nuovo studente al dizionario:
dictAgg = {
    "Paolo": {"eta": 25, "corso": "Ingegneria", "media": 27.8}
} 
studenti.update(dictAgg)
print(f'Il nuovo studente aggiunto e: {dictAgg}')




#5)Modifica il corso di Giulia in "Farmacia".
studenti["Giulia"]["corso"] = "Farmacia"
print(f'I dati di Giulia ora risultano essere: {studenti["Giulia"]}')




#6)Rimuovi lo studente più giovane dal dizionario.
etaSorted = sorted([y["eta"] for y in studenti.values()])
lista_indici = []
studente_da_eliminare = []
for x, y in studenti.items():
    if y.get("eta") == etaSorted[0]:
        print(f'Lo studente piu giovane: {x}, e stato eliminato dalla lista')
        studente_da_eliminare.append(x)
for x in studente_da_eliminare:
    del studenti[x]



#7)Crea una lista di tutti gli studenti con media maggiore o uguale a 28.
lista_studenti = []
for x, y in studenti.items():
    if y.get("media") > 28:
        lista_studenti.append(x)
print(f'Gli studenti con la media maggiore sono: {lista_studenti}')




#8)Ordina gli studenti per media (dal più alto al più basso) e stampali.
media_studenti = sorted([x["media"] for x in studenti.values()])
media_studenti.sort(reverse=True)
print(f'Le medie degli studenti ordinate sono: {media_studenti}')


"""
9)Conta quanti studenti sono iscritti a ogni corso (usa un dizionario di frequenze).
10)Scrivi una funzione che accetta questo dizionario e restituisce un nuovo dizionario con solo nomi e medie.
"""