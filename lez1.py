lista = [1,2,4,5,6,7,8,9,12,13,15,26,12,12,9]
controllati = []

for i in range(len(lista)):
    x = lista[i]
    counter_uguali = 0
    for elem in lista[i+1:]:
        if x not in controllati:
            if x == elem:
                counter_uguali += 1
                controllati.append(x)
                break
        else:
            continue
print(controllati)


########### Esercizio 2 ############

##Scrivi un programma che chieda due numeri all'utente tramite la funzione input e mostri il più grande tra i due utilizzando la funzione print.##
##Per quanto Python disponga di una funzione max(), siete invitati ad utilizzare le istruzioni istruzioni if, elif ed else per la scrittura dell'algoritmo.##
    
x = input("inserisci un numero: ")
y = input("inserisci un altro numero: ")

if (x > y):
    print("il numero piu alto è:", x)
elif (x == y):
    print("i due numeri sono uguali")
else:
    print("il numero piu alto è:", y)

####### Esercizio 3 #######

##Scrivi un programma che chieda tre numeri a, b, c all'utente e mostri il più grande tra loro.

a = input("inserisci un numero:")
b = input("inserisci un numero:")
c = input("inserisci un numero:")

lista_input = [a , b , c]

input_massimo = max(lista_input)

print("il numero piu alto è:", input_massimo)



#### Esercizio 4 #####

####Scrivi un programma che, data una lista di numeri, fornisca in output il maggiore tra tutti gli elementi della lista.

lista_numeri = [1,7,8,4,0,12,7,56,34,2]
nuemro_massimo = max(lista_numeri)

print("i numeri sono:", lista_numeri)

print("il numero piu grande è", nuemro_massimo)


#### Esercizio 5 ######

##Scrivi un programma che chieda all'utente una stringa composta da un solo carattere e dica se si tratta di una vocale oppure no.

carattere_inserito = input("inserisci un carattere: ").lower()
vocali = "aeiou"

if carattere_inserito in vocali:
    print("hai digitato una vocale")
else:
    print("hai digitato una costate")


### Esercizio 6 ####

##Scrivi un semplice programma che, data una lista di numeri, sommi tra loro tutti gli elementi.

lista_numri_somma = [1,6,23,56,74]
risultato = 0

for x in lista_numri_somma:
    risultato += x

print("il risultato è:", risultato)