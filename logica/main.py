from service import Richieste
import uvicorn
import colorama
from colorama import Fore, Back, Style
colorama.init(autoreset=True)

r = Richieste()

print(Fore.GREEN+r.get_prodotti())
cod_richiesto = input(Fore.LIGHTRED_EX+"inserisci l' articolo interessato (primo valore): ")

print(Fore.GREEN+f"Ci sono {r.get_disponibilita(cod_richiesto)} pacchetti disponibili")

pezzi = int(input(Fore.LIGHTRED_EX+"Quanti pezzi vuoi acquistare?: "))

print(Fore.GREEN+f"Il prezzo è: {r.get_prezzo(cod_richiesto, pezzi)/100}€")


