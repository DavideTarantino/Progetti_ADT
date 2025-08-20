from service import Richieste
import uvicorn
import colorama
from colorama import Fore
colorama.init(autoreset=True)

r = Richieste()

#PRINT DELLA LISTA PRODOTTI
print(Fore.GREEN+r.get_prodotti())


#VERIFICA DELLA DISPONIBILITA
while True:
    cod_richiesto = input(Fore.LIGHTRED_EX+"inserisci l' articolo interessato (primo valore): ")
    risultato = r.get_disponibilita(cod_richiesto)

    if risultato == "Nessuna scelta effettuata":
        print(Fore.RED+risultato)
        continue
    if risultato == "Inserisci un codice valido!":
        print(Fore.RED+risultato)
        continue
    else:
        print(Fore.GREEN+f"Ci sono {risultato} pacchetti disponibili")
        break

pr = []
while True:
    pezzi = input(Fore.LIGHTRED_EX+"Quanti pezzi vuoi acquistare?: ")
    risultato = r.get_prezzo(cod_richiesto, pezzi)
    disponibili = r.get_disponibilita(cod_richiesto)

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
        print(Fore.GREEN+f"Il prezzo è: {risultato/100}€")
        pr.append(risultato)
        break


return_value = r.acquisto(r.monete,pr[0])

if return_value == "success":
    r.put_acquisto(cod_richiesto,pezzi)



