import requests
import json
import colorama
from colorama import Fore
colorama.init(autoreset=True)

class Richieste():
    def __init__(self):
        pass
    
    def get_prodotti(self):
        x = requests.get(f"http://127.0.0.1:8888/prodotti")
        content = [(item['codice_articolo'],item['nome']) for item in x.json()]
        return '\n'.join([f"{codice_articolo}, {nome_sigarette}" for codice_articolo,nome_sigarette in content])

    def get_disponibilita(self,codice_articolo):
        try:
            if not codice_articolo:
                return 'Nessuna scelta effettuata'
            x = requests.get(f"http://127.0.0.1:8888/disponibilita?codice_articolo={codice_articolo}")
            return x.json()['quantita']
        except Exception:
            return "Inserisci un codice valido!"
    
    
    
    def get_prezzo(self,codice_articolo, pezzi):
        try:
            if not pezzi:
                return "Inserisci un numero!"
            x = requests.get(f"http://127.0.0.1:8888/disponibilita?codice_articolo={codice_articolo}")
            risultato = int(x.json()['prezzo'])
            pezzi_int = int(pezzi)
            return risultato * pezzi_int
        except Exception:
            return "Inserisci una quantità valida"
    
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
        