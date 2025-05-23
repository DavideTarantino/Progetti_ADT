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


lista_1 = [12,23,34,45,56,67,78,89,90,13]
lista_2 = [32,43,54,65,76,87,98,53,75,97]

massimo_lista1 = 0
massimo_lista2 = 0
minimo_lista1 = 0 
minimo_lista2 = 0 

for x in lista_1:
    for elem in lista_1[i+1]:
        if x > elem:
            lista_1.append(elem)
    else:
        continue
    


