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

