import requests
import json

class Richieste():
    def __init__(self):
        pass
    
    def get_prodotti(self):
        x = requests.get(f"http://127.0.0.1:8888/prodotti")
        content = [(item['codice_articolo'],item['nome']) for item in x.json()]
        return '\n'.join([f"{codice_articolo}, {nome_sigarette}" for codice_articolo,nome_sigarette in content])

    def get_disponibilita(self,codice_articolo):
        x = requests.get(f"http://127.0.0.1:8888/disponibilita?codice_articolo={codice_articolo}")
        return x.json()['quantita']

    def get_prezzo(self,codice_articolo, pezzi):
        x = requests.get(f"http://127.0.0.1:8888/disponibilita?codice_articolo={codice_articolo}")
        risultato = int(x.json()['prezzo'])
        pezzi_int = int(pezzi)
        return risultato * pezzi_int
    
    