import methods



"""1) Inverti una stringa
Crea una funzione che inverte una stringa passata come parametro. """

stringa_da_invertire = "impossibile"
print(methods.InvertiStringa(stringa_da_invertire))


"""2) Inverti una lista manualmente
Scrivi una funzione che inverte una lista senza usare [::-1] o reversed(). """

lista_da_invertire = [1,"wao",3,4,"ciao",6,7,"ciaone",9,10]
print(methods.InvertiLista(lista_da_invertire))


"""3) Conta parole in una frase
Scrivi una funzione che conta quante volte appare ogni parola in una frase. """

frase = "ciao mi chiamo Davide Tarantino , anzi , non sono io che mi chiamo Davide Tarantino , gli altri mi chiamano Davide Tarantino"
print(methods.ContaParole(frase))


"""4) Conta caratteri
Data una stringa, conta quante volte compare ogni carattere (ignorando maiuscole/minuscole).
Esempio: "Ciaoc" → { 'c':2, 'i':1, 'a':1, 'o':1 } """

frase_caratteri="ciao mi chiamo Davide Tarantino ed ho venti anni"
print(methods.ContaCaratteri(frase_caratteri))



"""5) Controlla sottostringa
Scrivi una funzione che controlla se una parola è contenuta in una frase (senza usare in).
 """

frase = "ciao mi chiamo davide tarantino ed abito ad aiello del sabato"
print(methods.TrovaParolaNellaFrase(frase))


"""6) Secondo elemento più grande
Data una lista di numeri, trova il secondo elemento più grande.
non usare sort()  """

lista_di_numeri = [1,3,5,6,8,9,4,23,67,11,7]
print(methods.FindSecondoNumero(lista_di_numeri))


"""7) Verifica lista ordinata
Scrivi una funzione che verifica se una lista è ordinata in modo crescente. """

lista_numeri = [1,3,5,6,8,9,4,23,67,11,7]
print(methods.OrdinaLista(lista_numeri))


"""8) Palindromo
Scrivi una funzione che verifica se una parola è palindroma (es. "radar"). """


parola_da_invertire = input("inserisci una parola per verificare se e palindroma: ")
print(methods.ParolaPalindroma(parola_da_invertire))


"""9) Trova il massimo in una lista
Scrivi una funzione che prende una lista di numeri e restituisce il massimo. """


lista_di_numeri_max = [1,2,3,4,5,6,7,8,9,10]
print(methods.FindMassimoNumero(lista_di_numeri_max))


"""10) Ordinamento
Scrivi una funzione che prende una lista di numeri e l'ordine (ASC o DESC) e la restituisce ordinata in modo ascendente oppure discendente """

lista_numeri_ord = [1,4,6,8,3,5,7]
print(methods.OrdinaListaAscDesc(lista_numeri_ord))


"""11) Numeri primi in un intervallo
Scrivi una funzione che restituisce tutti i numeri primi tra 1 e 100. """

print(methods.NumeriPrimi())


"""12) Lista senza duplicati
Scrivi una funzione che prende una lista e restituisce una nuova lista senza duplicati, mantenendo l’ordine.
Esempio: [1, 2, 2, 3] -> [1, 2, 3] """


lista_duplicati = [1,1,4,6,8,8,9,9,12,23]
print(methods.NonDuplicati(lista_duplicati))