"""programmazione ad oggetti"""
"""un oggetto è l'istanza di un entita con delle caratteristiche, un esempio puo essere una variabile"""
"""ogni oggetto ha degli attributi e puo contenere anche dei metodi"""
"""una classe definisce com'e fatto l'oggetto, l'oggetto appartiene quindi ad una classe"""
"""INCAPSULAMENTO-EREDITARIETA-POLIMORFISMO"""
"""ogni classe ha un costruttore che permette di creare oggetti a partire da essa"""
"""Self serve per riferirsi all'attributo dell'oggetto specifico nel quale si sta lavorando"""
"""una classe puo ereditare attributi e metodi da altre classi"""


#definizione della classe
class Persona:
    #definisco gli attributi
    nome: str
    cognome: str
    eta: int

    #definisco il costruttore esplicito e gli dico cosa voglio in imput
    def __init__(self,nome,cognome,eta):
        #faccio le assegnazioni
        self.nome = nome
        self.cognome=cognome
        self.eta = eta

    #definisco la funzione
    def check_anno_nascita(self):
        return 2025 - self.eta



#identifica il punto di partenza dell'esecuzione del file 
if __name__ == '__main__':
    #creo un oggetto istanza della classe persona
    p = Persona("Mario","Rossi",45)
    anno_nascita = p.check_anno_nascita()
    print(f'{p.nome} {p.cognome} è nato nel {anno_nascita}')




#definizione della classe
class Persona:
    #definisco gli attributi
    nome: str
    cognome: str
    eta: int

    #creo il costruttore implicito
    def __init__(self):
        pass
    
    #definisco la funzione
    def check_anno_nascita(self):
        return 2025 - self.eta
    
    
#identifica il punto di partenza dell'esecuzione del file 
if __name__ == '__main__':
    #creo un oggetto istanza della classe persona facendolo usando il costruttore implicito
    p = Persona()
    p.nome = "Mario"
    p.cognome = "Rossi"
    p.eta = 19
    anno_nascita = p.check_anno_nascita()
    print(f'{p.nome} {p.cognome} è nato nel {anno_nascita}')


#creo una classe a partire da un'altra    
class PersonaDue(Persona):
    def __init__(self):
        pass
    def check_anno_nascita(self,fattore):
        return 2025 - self.eta*fattore
    
if __name__ == '__main__':
    p = PersonaDue()
    p.nome = "Mario"
    p.cognome = "Rossi"
    p.eta = 19
    anno_nascita = p.check_anno_nascita(4)
    print(f'{p.nome} {p.cognome} è nato nel {anno_nascita}')