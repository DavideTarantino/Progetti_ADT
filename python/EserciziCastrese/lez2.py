impiegato_1 = {
    "nome" : "Mario",
    "cognome" : "Rossi",
    "eta" : 30,
    "sposato" : False,
    "telefono" : {
        "personale" : 3333333333,
        "lavoro" : 4444444444,
        "fax" : None
    },
    "lavoro" : {
        "azienda" : "italpetrolcemenchimica srl",
        "sede" : "Milano",
        "responsabile" : {
            "nome" : "Ignazio",
            "cognome" : "Pignacelli",
            "ruolo" : "direttore generale"
        },
        "stipendio" : {
            "RAL" : 33000,
            "scatti" : 2,
            "benefit" : ["buoni pasto", "assicurazione", "posteggio aziendale"]
        }
    }
}


#riferimento implicito
nome_impiegato = impiegato_1["nome"]

#riferimento esplicito
nome_impiegato_esplicito = impiegato_1.get("nome")

#entrare nel secondo annidamento in modo implicito
azienda = impiegato_1["lavoro"]["azienda"]

#entrare nel secondo annidamento in modo esplicito
azienda_esplicita = impiegato_1.get("lavoro").get("azienda")

#voglio il nome del responsabile
nome_responsabile = impiegato_1.get("lavoro").get("respondabile").get("nome")

#voglio vedere le chiavi del mio dizionario
print(impiegato_1.keys())

#voglio prendere le chiavi di un solo dizionario annidato
print(impiegato_1.get("lavoro").keys())

for k in impiegato_1.keys():
    if type(impiegato_1[k]) == dict:
        for k2 in impiegato_1[k].keys():
            print(impiegato_1[k][k2])
    else:
        print(impiegato_1[k])

#cambio il valore nel mio dizionario senza modificare quello originario, senza la funzione copy sarebbe cambiato anche l'originale
impiegato_2 = impiegato_1.copy()
impiegato_2["nome"] = "Maria"

#voglio eliminare una chiave all'interno del dizionario
impiegato_2.pop("cognome")
#oppure
del impiegato_2["eta"]

#voglio svuotare il dizionario
impiegato_2.clear()

#voglio creare una tupla nella quale visualizzare le specifiche del dizionario 
print(impiegato_2.items())

#voglio aggiungere una nuova chiave-valore all'interno di un dizionario 
impiegato_1["chiave_di_prva"] = "valore_di_prova"

#una funzione e un insieme di istruzioni che vengono raggruppate sotto un nome(firma)
#nello stesso file non possono esistere due funzioni con lo stesso nome 
#esempio
def somma(a,b):
    return a+b

def saluti():
    return"CIAO"

def saluta():
    print("ciao")

#utilizzo
print(somma(1,2))
print(somma(5,7))

print(saluti())

saluta()