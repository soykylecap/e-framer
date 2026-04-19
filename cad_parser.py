import ezdxf
import sys

PLANO = r"Panel.dxf"

try:
    doc = ezdxf.readfile(PLANO)
except IOError:
    print(f"No es un archivo DXF.")
    sys.exit(1)
except ezdxf.DXFStructureError:
    print(f"No es un archivo DXF valido.")
    sys.exit(2)

model_space = doc.modelspace()
view_port = doc.paperspace("Bastidor Sur")

entidades = list()

for entidad in model_space.query("INSERT"):  # INSERT es como AutoCAD llama a los bloques
    #print(entidad.dxf.name)          # nombre del bloque
    primer_bloque = entidad
    break
    #entidades.append(entidad)

atributo = primer_bloque.attribs[0]

blk = doc.blocks
print (blk)



