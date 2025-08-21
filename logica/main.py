from .service import Richieste
import uvicorn
import colorama
from colorama import Fore
colorama.init(autoreset=True)

r = Richieste()

cod_macchinetta = []
print(r.get_macchinette()[0])
codici = r.get_macchinette()[1]

#PRINT DELLA LISTA PRODOTTI
while True:
    codice_macchinetta = input("Inserisci il codice della macchinetta: ")
    if not codice_macchinetta:
        print("inserisci un numero")
        continue
    try:
        codice_macchinetta_integer = int(codice_macchinetta)
    except ValueError:
        print("metti un numero valido..... strunz")
        continue
    if codice_macchinetta_integer not in codici:
        print("strunz mitt' o codice buon")
        continue
    risultato = (Fore.GREEN+r.get_prodotti(codice_macchinetta))
    if risultato == "Prodotti non recuperati":
        print(Fore.RED+risultato)
        continue
    if risultato == "errore":
        print(Fore.RED+risultato)
        continue
    else:
        print(Fore.GREEN+risultato)
        cod_macchinetta.append(codice_macchinetta_integer)
        break



#VERIFICA DELLA DISPONIBILITA
id_ric = []
while True:
    id_richiesto = input(Fore.LIGHTRED_EX+"inserisci il numero abbinato all'articolo interessato: ")
    risultato = r.get_disponibilita(id_richiesto,cod_macchinetta[0])
    if not id_richiesto:
        print("strunz miett o nummr")
        continue
    if risultato == "Nessuna scelta effettuata":
        print(Fore.RED+risultato)
        continue
    if risultato == "Inserisci un codice valido!":
        print(Fore.RED+risultato)
        continue
    else:
        print(Fore.GREEN+f"Ci sono {risultato} pacchetti disponibili")
        id_ric.append(id_richiesto)
        break


#CALCOLO PREZZO PER QUANTITA
pr = []
while True:
    pezzi = input(Fore.LIGHTRED_EX+"Quanti pezzi vuoi acquistare?: ").strip()
    risultato = r.get_prezzo(id_ric[0],cod_macchinetta[0], pezzi)
    disponibili = r.get_disponibilita(id_richiesto,cod_macchinetta[0])

    if risultato == "Inserisci un numero!":
        print(Fore.RED+risultato)
        continue
    if risultato == "Inserisci una quantità valida":
        print(Fore.RED+risultato)
        continue
    if int(pezzi) > int(disponibili):
        print("La quantità richiesta è maggiore della disponibilità")
        continue
    else:
        print(Fore.GREEN+f"Il prezzo è: {int(risultato)/100}€")
        pr.append(risultato)
        break


return_value = r.acquisto(r.monete,pr[0])

if return_value == "success":
    r.put_acquisto(cod_richiesto,pezzi)



