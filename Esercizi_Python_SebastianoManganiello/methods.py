#1
def InvertiStringa(stringa_da_invertire):
    stringa_invertita = ""
    for x in range(len(stringa_da_invertire) -1, -1, -1):
        stringa_invertita += (stringa_da_invertire[x])
    return(stringa_invertita)

#2
def InvertiLista(lista_da_invertire):
    lista_invertita = []
    for x in range(len(lista_da_invertire) -1,-1,-1):
        lista_invertita.append(lista_da_invertire[x])
    return(lista_invertita)


#3
parole_controllate = {}
def ContaParole(frase):
    parole_nella_frase = frase.split()
    for i in range(len(parole_nella_frase)):
        x = parole_nella_frase[i]
        for elem in parole_nella_frase:
            if x not in parole_controllate.keys():
                if x == elem:
                    parole_controllate[x] = 1
                    break
            else:
                parole_controllate[x] += 1
                break
    return parole_controllate


#4
lettere_controllate = {}
def ContaCaratteri(frase_caratteri):
    frase_in_piccolo = frase_caratteri.lower()
    for i in range(len(frase_in_piccolo)):
        x = frase_in_piccolo[i]
        for elem in frase_in_piccolo:
            if x not in lettere_controllate.keys():
                if x == elem:
                    lettere_controllate[x] = 1
                    break
            else:
                lettere_controllate[x] += 1
                break
    return lettere_controllate


#5
def TrovaParolaNellaFrase(frase):
    parola = input("inserisci una parola: ")
    if frase.find(parola) > -1:
        print("la parola è presente")
    else:
        print("la parola non e presente")


#6
def FindSecondoNumero(lista_di_numeri):
    ln = len(lista_di_numeri)
    for x in range(ln):
        massimo = lista_di_numeri[x]
        trovato = False

        for y in range(x+1,ln):
            if lista_di_numeri[y] > massimo:
                trovato = True
                massimo = lista_di_numeri[y]
                indiice_trovato = y
        if trovato:
            occ = lista_di_numeri[x]
            lista_di_numeri[x] = lista_di_numeri[indiice_trovato]
            lista_di_numeri[indiice_trovato] = occ

    return lista_di_numeri[1]


#7
def OrdinaLista(lista_numeri):
    ln = len(lista_numeri)
    for x in range(ln):
        massimo = lista_numeri[x]
        trovato = False

        for y in range(x+1,ln):
            if lista_numeri[y] > massimo:
                trovato = True
                massimo = lista_numeri[y]
                indiice_trovato = y
        if trovato:
            occ = lista_numeri[x]
            lista_numeri[x] = lista_numeri[indiice_trovato]
            lista_numeri[indiice_trovato] = occ

    return lista_numeri


#8
def ParolaPalindroma(parola_da_invertire):
    parola_invertita = ""
    for x in range(len(parola_da_invertire) -1, -1, -1):
        parola_invertita += (parola_da_invertire[x])
    if parola_da_invertire == parola_invertita:
        print("la parola è palindroma")
    else:
        print("la parola non e palindroma")


#9
def FindMassimoNumero(lista_di_numeri_max):
    ln = len(lista_di_numeri_max)
    for x in range(ln):
        massimo = lista_di_numeri_max[x]
        trovato = False

        for y in range(x+1,ln):
            if lista_di_numeri_max[y] > massimo:
                trovato = True
                massimo = lista_di_numeri_max[y]
                indiice_trovato = y
        if trovato:
            occ = lista_di_numeri_max[x]
            lista_di_numeri_max[x] = lista_di_numeri_max[indiice_trovato]
            lista_di_numeri_max[indiice_trovato] = occ

    return lista_di_numeri_max[0]


#10
def OrdinaListaAscDesc(lista_numeri_ord):
    condizione = input("vuoi la lista in ordine crescente o decrescente? ")
    ln = len(lista_numeri_ord)
    if condizione == 'decrescente':
        for x in range(ln):
            massimo = lista_numeri_ord[x]
            trovato = False

            for y in range(x+1,ln):
                if lista_numeri_ord[y] > massimo:
                    trovato = True
                    massimo = lista_numeri_ord[y]
                    indiice_trovato = y
            if trovato:
                occ = lista_numeri_ord[x]
                lista_numeri_ord[x] = lista_numeri_ord[indiice_trovato]
                lista_numeri_ord[indiice_trovato] = occ
        return lista_numeri_ord
    

    elif condizione == 'crescente':
        for x in range(ln):
            minimo = lista_numeri_ord[x]
            trovato = False

            for y in range(x+1,ln):
                if lista_numeri_ord[y] < minimo:
                    trovato = True
                    minimo = lista_numeri_ord[y]
                    indiice_trovato = y
            if trovato:
                occ = lista_numeri_ord[x]
                lista_numeri_ord[x] = lista_numeri_ord[indiice_trovato]
                lista_numeri_ord[indiice_trovato] = occ
        return lista_numeri_ord


    else:
        print("inserisci 'crescente' o 'decrescente'")


#11
def NumeriPrimi():
    for x in range(2,300):
        for y in range(2, x):
            if (x % y) == 0:
                break
        else: 
            print(x)


#12
def NonDuplicati(lista_duplicati):
    uno = set(lista_duplicati)
    due = list(uno)
    return(due)
