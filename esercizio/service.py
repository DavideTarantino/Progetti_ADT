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
            content_id = [(int(item.id)) for item in x]
            return '\n'.join([f"{id}, {nome}, €{prezzo_cent/100}" for id,nome,prezzo_cent in content]), content_id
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
    

        

    def acquisto(self,credito,costo):
        cred = credito
        lista_monete = []
        while True:
            f = input(Fore.WHITE+"1. 2€\n2. 1€\n3. 0.50€\n4. 0.20€\n5. 0.10€\n6. Conferma Transazione\n7. Annulla Transazione \n  Inserisci le monete: ")
            try:
                f = int(f)
            except:
                print(Fore.RED+"Inserisci un numero!")
                continue
            if (f < 1) or (f > 7):
                print(Fore.RED+'Il numero inserito non è disponibile nella selezione, inserire un numero valido')
                continue
            if (f == 7) and (cred > 0):
                print(Fore.GREEN+f"abbiamo emesso il resto di €{cred/100} arrivederci")
                return "stop"
            if f == 7:
                print(Fore.GREEN+'Grazie e arrivederci')
                return "stop"
            if f == 6:
                if cred > costo:
                    if cred - costo > 0:
                        cred = cred - costo
                        scelta = int(input(Fore.GREEN+f"Pacchetto acquistato! \n Il tuo credito residuo è pari a: €{cred/100}. \n Vuoi procedere ad un altro acquisto? \n  6. Procedi ad un nuovo acquiato \n  7. esci e ricevi il resto: "))
                        if scelta == 6:
                            return cred
                        if scelta == 7:
                            print(Fore.WHITE+f"Grazie per averci scelto, il resto e: €{cred/100}")
                            return "stop"
                if cred == costo:
                    cred = cred - costo
                    scelta =int(input(Fore.GREEN+f"Pacchetto acquistato! \n Il tuo credito residuo è pari a: €{cred/100}. \n Vuoi procedere ad un altro acquisto? \n  6. Procedi ad un nuovo acquiato \n  7. esci e ricevi il resto: "))
                    if scelta == 6:
                        break
                    if scelta == 7:
                        print(Fore.GREEN+f"Grazie per averci scelto")
                        return "stop"
                    
                else:
                    print(Fore.RED+"credito non sufficiente")
                    continue
            if f == 5:
                cred = cred + 10
                lista_monete.append(f)
                print(Fore.WHITE+f"il tuo credito è €{cred/100}")
                continue

            if f == 4:
                cred = cred + 20
                lista_monete.append(f)
                print(Fore.WHITE+f"il tuo credito è €{cred/100}")
                continue

            if f == 3:
                cred = cred + 50
                lista_monete.append(f)
                print(Fore.WHITE+f"il tuo credito è €{cred/100}")
                continue

            if f == 2:
                cred = cred + 100
                lista_monete.append(f)
                print(Fore.WHITE+f"il tuo credito è €{cred/100}")
                continue
            
            if f == 1:
                cred = cred + 200
                lista_monete.append(f)
                print(Fore.WHITE+f"il tuo credito è €{cred/100}")
                continue
