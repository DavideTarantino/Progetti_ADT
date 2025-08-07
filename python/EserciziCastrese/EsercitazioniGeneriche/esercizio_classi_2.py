class Veicolo:
    numero_ruote : int
    costo : int

    def __init__(self,numero_ruote,costo):
        self.costo = costo
        self.numero_ruote = numero_ruote
        

    def calcolo_consumo(self):
        consumo : str
        if self.carburante == "benzina":
            consumo = "12km/l"
        elif self.carburante == "diesel":
            consumo = "9km/l"
        elif self.carburante == "gas":
            consumo = "16km/l"
        else:
            "consumo non calcolabile"
        return consumo



class Auto(Veicolo):
    carburante: str
    nome_auto: str
    veicolo_id : int


    def __init__(self, carburante, nome_auto,veicolo_id):
        self.carburante = carburante
        self.nome_auto = nome_auto
        self.veicolo_id = veicolo_id

    def calcolo_consumo(self):
        consumo : str
        if self.carburante == "benzina":
            consumo = "12km/l"
        elif self.carburante == "diesel":
            consumo = "9km/l"
        elif self.carburante == "gas":
            consumo = "16km/l"
        else:
            "consumo non calcolabile"
        return consumo

class Moto(Veicolo):
    carburante: str
    nome_moto: str
    veicolo_id : int

    def __init__(self, carburante, nome_moto,veicolo_id):
        self.carburante = carburante
        self.nome_moto = nome_moto
        self.veicolo_id = veicolo_id

    def calcolo_consumo(self):
        consumo :str
        if self.carburante == "benzina":
            consumo = "13km/l"
        elif self.carburante == "elettricita":
            consumo = "20km/kw"
        else:
            "dati sul consumo non disponibili"
        return consumo

class Barca(Veicolo):
    carburante: str
    nome_barca: str
    veicolo_id : int

    def __init__(self, carburante, nome_barca,veicolo_id):
        self.carburante = carburante
        self.nome_barca = nome_barca
        self.veicolo_id = veicolo_id

    def calcolo_consumo(self):
        consumo : str
        if self.carburante == "benzina":
            consumo = "6km/l"
        elif self.carburante == "diesel":
            consumo = "14km/l"
        else:
            "dati sul consumo non disponibili"
        return consumo
    
class NegozioVeicoli:
    def popola_dict(self):
        return{
            a.veicolo_id:{
                "Modello": a.nome_auto,
                "Alimentazione": a.carburante,
                "Consumo Medio": consumo_auto
            },
            m.veicolo_id:{
                "Modello": m.nome_moto,
                "Alimentazione": m.carburante,
                "Consumo Medio": consumo_moto
            },
            b.veicolo_id:{
                "Modello": b.nome_barca,
                "Alimentazione": b.carburante,
                "Consumo Medio": consumo_barca
            },

        }

        

if __name__ == '__main__':
    a = Auto("benzina", "Fiat Panda", 1)
    consumo_auto = a.calcolo_consumo()
    m = Moto("elettricita", "Yamaha R6", 2)
    consumo_moto = m.calcolo_consumo()
    b = Barca("diesel", "Slice of Life", 3)
    consumo_barca = b.calcolo_consumo()
    n = NegozioVeicoli()
    veicoli = n.popola_dict()

    print(veicoli)