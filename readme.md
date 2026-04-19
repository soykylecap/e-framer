# Robot Marcador de Bastidores — Documentación del Proyecto

## Descripción general

Robot tipo plotter que recorre una tabla de madera (dos 2×4 ensamblados en 4×4, cara de 2" hacia arriba) marcando las posiciones de corte y ubicación de montantes. Lee un archivo DXF generado desde AutoCAD y traduce las coordenadas del plano a movimientos físicos sobre la madera.

---

## Hardware

### Estructura mecánica

- **Base:** dos 2×4 ensamblados formando un 4×4 estable, con la cara de 2" hacia arriba
- **Eje X:** tracción diferencial — dos motores NEMA 17, uno por rueda trasera
- **Eje Y:** correa GT2 — desplazamiento transversal de 9 cm
- **Eje Z:** servo SG90 — sube y baja el marcador

### Componentes electrónicos

| Componente | Cantidad | Notas |
|---|---|---|
| NEMA 17 (motor paso a paso) | 2 | Uno por rueda trasera (eje X) |
| Driver A4988 | 2 | Control de los NEMA 17 |
| ESP32 DevKit V1 (30 pines) | 1 | Controlador principal |
| SG90 servo | 1 | Eje Z — subir/bajar marcador |
| Fuente 12V 2A | 1 | Alimentación principal |
| Protoboard 830 puntos | 1 | |
| Cables dupont | varios | |
| Capacitores 100µF | varios | Estabilización de drivers |
| LEDs 5mm | varios | Indicadores |
| Kit de resistencias | 1 | |

> **Sourcing:** MercadoLibre Argentina

### Controlador

**ESP32 DevKit V1** corriendo **MicroPython**

Elegido sobre Arduino/C++ para mantener coherencia con el stack de aprendizaje en Python. Se comunica con la PC via **WiFi**.

---

## Software

### Pipeline general

```
Archivo DXF (AutoCAD)
        ↓
  ezdxf (Python)          ← extrae bloques de la capa "Bastidores"
        ↓
  shapely (Python)        ← calcula posiciones y geometría
        ↓
  Instrucciones de movimiento
        ↓
  ESP32 via WiFi          ← MicroPython ejecuta los movimientos
```

### Modulos 

- **main.py** Modulo principal de ejecución
- **cad_parser.py** Busca los bastidores en el DXF y los convierte en objetos
- **path_planner.py** Diseña el dibujo que va a imprimir y genera G-Code.
- **dashboard.py** Visualizar lo que se va a imprimir
- **robot_comms.py** Se comunica con el robot para enviar el G-Code.


### Datos de entrada — AutoCAD

- **Capa:** `Bastidores`
- **Tipo de objetos:** bloques dinámicos con atributos de texto personalizados
- **Atributos por bloque:**
  - Longitud original
  - Longitud de corte
  - Número de bastidor
  - Función: `solera` / `montante` / `alfeizar` / `dintel` / `jamba`
- **Escala del plano:** 1:1 en centímetros → las coordenadas del DXF son directamente las posiciones físicas en cm, sin transformación adicional

### Extracción de datos

- Generación de lista de corte vía **extracción de datos de AutoCAD**
- Lectura del DXF con la librería **`ezdxf`**

### Librerías Python (PC)

| Librería | Uso |
|---|---|
| `ezdxf` | Lectura del archivo DXF y extracción de bloques/atributos |
| `shapely` | Cálculo de posiciones y geometría espacial |

### Firmware (ESP32)

- Lenguaje: **MicroPython**
- Comunicación: **WiFi** (recibe instrucciones desde la PC)
- Control de motores: paso a paso via A4988
- Control de servo: PWM para eje Z

---

## Decisiones de diseño tomadas

- **Python sobre N8N:** Python elegido como inversión principal de aprendizaje — mayor profundidad y aplicabilidad para este caso de uso.
- **ESP32 + MicroPython sobre Arduino:** evita cambio de contexto entre C++ y Python, manteniendo el stack de aprendizaje coherente.
- **Escala 1:1 en el DXF:** elimina un paso de transformación de coordenadas, simplificando significativamente la capa de software del robot.
- **Tracción diferencial en X:** un NEMA 17 por rueda trasera permite giros y correcciones sin mecanismo adicional.

---

## Estado actual

- [ ] Componentes pedidos / en camino
- [ ] Montaje del hardware
- [ ] Firmware MicroPython (ESP32)
- [ ] Script Python de lectura DXF
- [ ] Integración WiFi PC ↔ ESP32
- [ ] Calibración y pruebas sobre madera

---

*Última actualización: abril 2026*
