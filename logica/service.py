import requests
import json
import colorama
from colorama import Fore
from api.services.read_prodotti_generale import lettura_prodotti
from api.services.verifica_disponibilità import verifica_disponibilita
from api.services.macchinetta import lettura_macchinette
colorama.init(autoreset=True)

class Richieste():
    def __init__(self):
        pass
    

    def get_macchinette(self):
        x = lettura_macchinette()
        if x == "errore":
            return "Errore nella ricerca delle macchinette"
        else:
            content = [(item.id,item.indirizzo) for item in x]
            vuoto = [(int(item.id)) for item in x]
            return '\n'.join([f"{id}, {indirizzo}" for id,indirizzo in content]),vuoto

    def get_prodotti(self,codice_macchinetta):
        try:
            x = lettura_prodotti(codice_macchinetta)
            if x == "errore":
                return "Prodotti non recuperati"
            content = [(item.id,item.nome,item.prezzo_cent) for item in x]
            return '\n'.join([f"{id}, {nome}, €{prezzo_cent/100}" for id,nome,prezzo_cent in content])
        except Exception:
            return "errore"

    def get_disponibilita(self,id,codice_macchinetta):
        try:
            if id is None:
                return 'Nessuna scelta effettuata'
            x = verifica_disponibilita(id,codice_macchinetta)
            return x.quantita
        except Exception as e:
            return f"Inserisci un codice valido! {e}"


    def get_prezzo(self,id: int,codice_macchinetta: int, pezzi: int):
        try:
            if not pezzi:
                return "Inserisci un numero!"
            x = verifica_disponibilita(id,codice_macchinetta)
            risultato = int(x.prezzo)
            pezzi_int = int(pezzi)
            return risultato * pezzi_int
        except Exception as e:
            print(f"Inserisci una quantità valida {e}")
            return "inserisci una quantità valida"
    
    def put_acquisto(self,codice_articolo,quantita):
        body = {
        "codice_articolo": f"{codice_articolo}",
        "quantita": quantita
        }
        x = requests.put(f"http://127.0.0.1:8888/magazzino/vendita", json=body)
        return x.status_code
    
    monete = {

        1.0: 100,

        2.0: 200,

        0.50: 50,

        0.20: 20,

        0.10: 10

    }
        
            
    def acquisto(self,monete,costo):
        credito = 0
        while credito < costo:
            f = (input(Fore.GREEN+"inserisci monete, accettiamo monete da 1€, 2€, 0.50€, 0.20€, 0.10€: "))
            if f == "":
                print(Fore.LIGHTRED_EX + "Nessuna moneta inserita, riprova")
                continue
            try:
                f = float(f)
            except ValueError:
                print(Fore.LIGHTRED_EX + "Valore non valido, inserire un numero")
                continue
            if monete.get(f) is None:
                print(Fore.LIGHTRED_EX+"Credito non accettato, Inserire credito valido")
            else:
                credito = credito + monete.get(f)
                print(Fore.LIGHTRED_EX+f"Credito: {credito/100}€")
        if credito - costo == 0:
            print(Fore.GREEN+"Grazie per averci scelto")
            return "success"
        else:
            print(Fore.GREEN+f"Grazie per averci scelto, il tuo resto è: {(credito - costo)/100}€")
            return "success"
        