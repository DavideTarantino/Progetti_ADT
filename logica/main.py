from service import Richieste
import uvicorn
import colorama
from colorama import Fore
colorama.init(autoreset=True)

r = Richieste()

print(Fore.GREEN+r.get_prodotti())
cod_richiesto = input(Fore.LIGHTRED_EX+"inserisci l' articolo interessato (primo valore): ")

print(Fore.GREEN+f"Ci sono {r.get_disponibilita(cod_richiesto)} pacchetti disponibili")

pezzi = int(input(Fore.LIGHTRED_EX+"Quanti pezzi vuoi acquistare?: "))

costo = r.get_prezzo(cod_richiesto, pezzi)

print(Fore.GREEN+f"Il prezzo è: {costo/100}€")

return_value = r.acquisto(r.monete,costo)

if return_value == "success":
    r.put_acquisto(cod_richiesto,pezzi)



