'''
STRUTTURA BASE DEL DIZIONARIO:
 
    {

        "nome":"",

        "cognome":"",

        "eta":0,

        "sesso":""

    }
1)Una delle persone cambia nome in ‘Maria’
2)Aggiungiamo l’indirizzo a tutte le persone
3)Delle persone minorenni non va mostrata l’età
4)Abbiamo commesso un errore di battitura sul cognome di una delle persone
5)Una persona (sfortunatamente) risulta deceduta, va creato un nuovo dizionario con la data di morte e svuotare quello precedente
'''
 
persona_1 = {
    "nome" : "Luca",
    "cognome" : "Bianchi",
    "eta" : 19,
    "sesso" : "Maschio"
}

persona_2 = {
    "nome" : "Marco",
    "cognome" : "Bandini",
    "eta" : 12,
    "sesso" : "Maschio"
}

persona_3 = {
    "nome" : "Diana",
    "cognome" : "Rossi",
    "eta" : 21,
    "sesso" : "Femmina"
}

persona_4 = {
    "nome" : "Lucrezia",
    "cognome" : "Storti",
    "eta" : 14,
    "sesso" : "Femmina"
}

persona_5 = {
    "nome" : "Gianluca",
    "cognome" : "Fierrv",
    "eta" : 27,
    "sesso" : "Maschio"
}

lista_persone = [persona_1, persona_2, persona_3, persona_4, persona_5]

#1)Una delle persone cambia nome in ‘Maria’
persona_4["nome"] = "Maria"
print(persona_4["nome"])

#2)Aggiungiamo l’indirizzo a tutte le persone
for x in lista_persone:
    x["indirizzo"] = "via contrada bosco 1"
print(lista_persone)


#3)Delle persone minorenni non va mostrata l’età
for x in lista_persone:
    if x["eta"] < 18:
        x["eta"] = ""
print(lista_persone)

#4)Abbiamo commesso un errore di battitura sul cognome di una delle persone
persona_5["cognome"] = "Fierro"
print(persona_5)

#5)Una persona (sfortunatamente) risulta deceduta, va creato un nuovo dizionario con la data di morte e svuotare quello precedente
gianluca_morte = persona_5.copy()
gianluca_morte["data_di_morte"] = "10/12/2024"
persona_5.clear()

print(gianluca_morte)
print(persona_5)