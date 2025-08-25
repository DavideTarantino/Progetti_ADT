from service import Richieste
import uvicorn
import colorama
from colorama import Fore
import random

colorama.init(autoreset=True)

r = Richieste()
cred = 0
a = [1, 2, 3]
cod_macchinetta = []
codice_macchinetta = random.choice(a)


while True:

    codici = r.get_macchinette()[1]

    #PRINT DELLA LISTA PRODOTTI
    while True:
        print(Fore.GREEN+f"Sei nella macchinetta N.{codice_macchinetta}")
        risultato = (r.get_prodotti(codice_macchinetta)[0])
        if risultato == "Prodotti non recuperati":
            print(Fore.RED+risultato)
            continue
        if risultato == "errore":
            print(Fore.RED+risultato)
            continue
        else:
            r.stampa_griglia(risultato)
            cod_macchinetta.append(codice_macchinetta)
            break


    #VERIFICA DELLA DISPONIBILITA
    id_ric = []
    while True:
        identificativi = r.get_prodotti(cod_macchinetta[0])[1]
        id_richiesto = input(Fore.GREEN+"inserisci il numero abbinato all'articolo interessato: ")
        risultato = r.get_disponibilita(id_richiesto,cod_macchinetta[0])
        if not id_richiesto:
            print(Fore.RED+"inserisci un numero!")
            continue
        if risultato == "Nessuna scelta effettuata":
            print(Fore.RED+risultato)
            continue
        if risultato == "Inserisci un codice valido!":
            print(Fore.RED+risultato)
            continue
        try:
            id_richiesto = int(id_richiesto)
        except:
            print(Fore.RED+"Hai inserito una lettera, inserisci un numero!")
            continue
        if id_richiesto not in identificativi:
            print(Fore.RED+"prodotto non esistente")
            continue
        else:
            print(Fore.WHITE+f"Ci sono {risultato} pacchetti disponibili")
            id_ric.append(id_richiesto)
            break


    #CALCOLO PREZZO PER QUANTITA
    pr = []
    pez = []
    while True:
        pezzi = input(Fore.GREEN+"Quanti pezzi vuoi acquistare?: ")
        disponibili = r.get_disponibilita(id_richiesto,cod_macchinetta[0])
        try:
            pezzi = int(pezzi)
        except:
            print(Fore.RED+"Inserisci una quantita valida!")
            continue            
        if not pezzi:
            print("Inserisci qualcosa")
            continue
        if pezzi < 1:
            print(Fore.RED+"Castrese noi non accettiamo numeri negativi, per favore paga le sigarette non come mario")
            continue
        risultato = r.get_prezzo(id_ric[0],cod_macchinetta[0], pezzi)
        if risultato == "Inserisci un numero!":
            print(Fore.RED+risultato)
            continue
        if risultato == "Inserisci una quantità valida":
            print(Fore.RED+risultato)
            continue
        if int(pezzi) > int(disponibili):
            print(Fore.RED+"La quantità richiesta è maggiore della disponibilità")
            continue
        else:
            print(Fore.WHITE+f"Il prezzo è: {int(risultato)/100}0€")
            pr.append(risultato)
            pez.append(pezzi)
            break


    return_value = r.acquisto(cod_macchinetta[0],cred,pr[0])
    if type(return_value) == int:
        cred = cred + return_value
        r.update_giacenza(cod_macchinetta[0],id_ric[0],pez[0])
    if return_value == 'stop_post_acquisto':
        r.update_giacenza(cod_macchinetta[0],id_ric[0],pez[0])
        break
    if return_value == 'stop':
        break



