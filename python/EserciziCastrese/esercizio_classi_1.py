"""Creare classe FiguraGeometrica con metodi di classe area perimetro
Creare Quadrato che estende FiguraGeometrica 
Creare Cerchio che estende FiguraGeometrica
implementare i metodi area e perimetro delle classi figlie individuando gli attributi necessari"""

class FiguraGeometrica:
    lato: int

    def __init__(self):
        pass

    def area(self):
        return self.lato*self.lato
    
    def perimetro(self):
        return self.lato*4
    

class Quadrato(FiguraGeometrica):

    def __init__(self, lato):
        self.lato = lato

class Cerchio(FiguraGeometrica):
    raggio: int

    def __init__(self, raggio):
        self.raggio = raggio

    def area(self):
        diametro = self.raggio*self.raggio
        return 3.14*diametro
    
    def perimetro(self):
        return 2*3.24*self.raggio  
    

if __name__ == '__main__':
    q = Quadrato(5)
    calcolo_perimetro = q.perimetro()
    calcolo_area = q.area()
    print(f'Il perimetro del quadrato è {calcolo_perimetro}, l area è {calcolo_area}')

    c = Cerchio(3)
    calcolo_perimetro_cerchio = c.perimetro()
    calcolo_area_cerchio = c.area()
    print(f'Il perimetro del cerchio è {calcolo_perimetro_cerchio}, l area è {calcolo_area_cerchio}')


