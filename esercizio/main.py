from service import Richieste
import uvicorn
import colorama
from colorama import Fore
import random
from api.services.read_cassette import lettura_cassetta_somma

colorama.init(autoreset=True)
a = random.randrange(1,3)
r = Richieste()
cred = 0
cod_macchinetta = []
while True:
    ir = []
    d = [1,2]
    scelt = input("Vuoi scegliere una macchinetta specifica oppure scegliere una a caso?\n1) Scegli\n2) Casuale\nInserisic la tua preferenza: ")
    try:
        scelt = int(scelt)
    except:
        print("inserire un valore valido")
        continue
    while True:  
        if scelt == 1:
            print(Fore.WHITE+r.get_macchinette()[0])
            codice_macchinetta = input("Inserisci l'id della macchinetta che vuoi utilizzare: ")
            if codice_macchinetta is None:
                print('inserisci un valore')
                continue
            try:
                codice_macchinetta = int(codice_macchinetta)
            except:
                print('inserisci un valore valido')
                continue
            if codice_macchinetta != 1 and codice_macchinetta != 2 and codice_macchinetta != 1:
                print('inserire un numero tra quelli mostrati')
                continue
            if codice_macchinetta < 0:
                print('non accettiamo numeri negativi')
                continue
            else:
                break
        if scelt == 2:
            codice_macchinetta = a
            break
        if scelt not in d:
            print("inserisci una scelta presente nella lista")
            continue

    while 99 not in ir:
        while True:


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
                id_richiesto = input(Fore.GREEN+"inserisci il numero abbinato all'articolo interessato:\nSe vuoi uscire dalla fase di acquisto seleziona 99\nInserisci scelta: ")
                if not id_richiesto:
                    print(Fore.RED+"inserisci un numero!")
                    continue
                try:
                    id_richiesto = int(id_richiesto)
                except:
                    print(Fore.RED+"Hai inserito una lettera, inserisci un numero!")
                    continue
                if int(id_richiesto) == 99:
                    # Azzerare il credito e gestione del resto
                    print(Fore.GREEN+f"Il resto di {cred/100}0€, Arrivederci")
                    cred = 0
                    break
                risultato = r.get_disponibilita(id_richiesto,cod_macchinetta[0])
                if risultato == "Nessuna scelta effettuata":
                    print(Fore.RED+risultato)
                    continue
                if risultato == "Inserisci un codice valido!":
                    print(Fore.RED+risultato)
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
                if int(id_richiesto) == 99:
                    break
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

            if int(id_richiesto) == 99:
                ir.append(99)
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



