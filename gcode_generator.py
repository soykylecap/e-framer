


def trazar_linea(x1, y1, x2, y2):
     return [
         f"G0 X{x1} Y{y1}",
         "M3",
         f"G1 X{x2} Y{y2}",
        "M5"
     ]


def generar_gcode(trazos):
    lineas = []
    # encabezado
    lineas.append("G21")   # milímetros
    lineas.append("G90")   # coordenadas absolutas
    lineas.append("F500")  # velocidad
    
    # acá van los trazos
    for trazo in trazos:
        x1, y1, x2, y2 = trazo
        resultado = trazar_linea(x1, y1, x2, y2)
        for linea in resultado:
            lineas.append(linea)
    
    # pie
    lineas.append("M5")
    lineas.append("G0 X0 Y0")

    
    return "\n".join(lineas)

trazos = [
    (0, 0, 0, 4.5),   # trazo vertical
    (0, 0, 4.5, 4.5), # trazo diagonal
]

contenido = generar_gcode(trazos)

with open ("soleras.gcode", "w") as archivo:
    archivo.write(contenido)

