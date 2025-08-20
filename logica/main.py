from service import Richieste
import uvicorn

r = Richieste()

print(r.get_prodotti())
cod_richiesto = input("inserisci l' articolo interessato (primo valore): ")


print('Ci sono',r.get_disponibilita(cod_richiesto),' pacchetti disponibili')
