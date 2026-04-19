
class Bastidor:
    def __init__(self, numero, longitud):
        self.numero = numero
        self.longitud = longitud
        self.elementos = []

    def agregar_elemento(self, elemento):
        self.elementos.append(elemento)


class Pieza:
    def __init__(self, seccion, posicion, largo):
        self.seccion = seccion
        self.posicion = posicion
        self.largo = largo
        self.simbolo = ""

    def info(self):
        print (f"[{self.simbolo}] S:{self.seccion} L:{self.largo} P:{self.posicion}")


class Montante(Pieza):
    def __init__(self, seccion, posicion, largo, simbolo, referencia, elemento_horizontal=None):
        super.__init__(seccion, posicion, largo)
        self.simbolo = simbolo
        self.referencia = referencia
        self.elemento_horizontal = elemento_horizontal

class Jamba(Pieza):
    def __init__(self, seccion, posicion, largo, simbolo, referencia):
        super.__init__(seccion, posicion, largo)
        self.simbolo = simbolo
        self.referencia = referencia




def trazar_linea(x1, y1, x2, y2):
     return [
         f"G0 X{x1} Y{y1}",
         "M3",
         f"G1 X{x2} Y{y2}",
        "M5"
     ]

