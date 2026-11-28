
# generar_anomalias.py
# Genera datos SIMULADOS para probar DBSCAN.
# No son mediciones reales del sensor.

import os
import numpy as np
import pandas as pd

# Ubicacion de las carpetas
carpeta_codigo = os.path.dirname(os.path.abspath(__file__))
carpeta_proyecto = os.path.dirname(carpeta_codigo)
carpeta_datos = os.path.join(carpeta_proyecto, "datos")

os.makedirs(carpeta_datos, exist_ok=True)

# Configuracion
FS = 100
N_MUESTRAS = 200

# Generador aleatorio para repetir la misma simulacion
rng = np.random.default_rng(42)

# Seis señales simuladas con valores diferentes
configuraciones = [
    (110, 14, 1.5),
    (-60, 26, 2.0),
    (180, 1, 0.5),
    (110, 13, 1.7),
    (-60, 25, 2.2),
    (180, 1, 0.6)
]

filas = []

for ventana, (offset, amplitud, frecuencia) in enumerate(configuraciones):

    tiempo = np.arange(N_MUESTRAS) / FS

    ruido = rng.normal(
        0,
        amplitud * 0.25,
        N_MUESTRAS
    )

    valores = (
        offset
        + amplitud * np.sin(2 * np.pi * frecuencia * tiempo)
        + ruido
    )

    for muestra, valor in enumerate(valores):

        filas.append({
            "ventana": ventana,
            "muestra": muestra,
            "valor": valor,
            "etiqueta": "simulada"
        })

# Crear archivo CSV
anomalias = pd.DataFrame(filas)

ruta_salida = os.path.join(
    carpeta_datos,
    "anomalias.csv"
)

anomalias.to_csv(ruta_salida, index=False)

print("===================================")
print(" ARCHIVO DE ANOMALIAS GENERADO")
print("===================================")
print("Ventanas simuladas:", len(configuraciones))
print("Muestras por ventana:", N_MUESTRAS)
print("Total de registros:", len(anomalias))
print("Archivo guardado en:")
print(ruta_salida)
print("\nIMPORTANTE: son datos simulados.")
