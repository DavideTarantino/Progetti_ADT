import json


def lettura_cassetto():
    with open("cassetto.json") as cassetta_resto:
        f = json.load(cassetta_resto)
        return f
        
def scrittura_cassetto(dati):
    with open("cassetto.json", "w") as f:
        json.dump(dati, f)
        
def compra_sigarette():
    cassetto = lettura_cassetto()
    monete = cassetto["monete_disponibili"]
    
    cliente = int(input("inserisci monete: "))
    
    prezzo = 5
    
    
    resto = cliente - prezzo
    
    monete += cliente
    monete -= resto
    
    cassetto["monete_disponibili"] = monete
    
    scrittura_cassetto(cassetto)
    
compra_sigarette()
    

monete = {

    1: 100,

    2: 200,

    0.50: 50,

    0.20: 20,

    0.10: 10

}
    