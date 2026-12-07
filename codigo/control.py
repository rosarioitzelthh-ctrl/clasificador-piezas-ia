
# control.py - Bucle de control con deteccion de anomalias
# Semana 13 - Detector + Clasificador

import serial
import time
import os
import numpy as np
import pandas as pd
import joblib

# ==========================================
# CONFIGURACION
# ==========================================

PUERTO = 'COM4'
BAUDIOS = 115200
N_MUESTRAS = 200

FS = 100.0
UMBRAL = 5
CONFIANZA_MINIMA = 0.6

# ==========================================
# UBICAR Y CARGAR LOS MODELOS
# ==========================================

carpeta_codigo = os.path.dirname(os.path.abspath(__file__))
carpeta_proyecto = os.path.dirname(carpeta_codigo)

ruta_modelo = os.path.join(carpeta_proyecto, 'modelo.pkl')
ruta_detector = os.path.join(carpeta_proyecto, 'detector.pkl')

# Cargar clasificador
clas = joblib.load(ruta_modelo)

modelo = clas['modelo']
escalador = clas['escalador']
columnas = clas['columnas']

# Cargar detector de anomalias
det = joblib.load(ruta_detector)

autoencoder = det['autoencoder']
escalador_det = det['escalador']
columnas_det = det['columnas']
umbral_det = det['umbral']

# ==========================================
# 1. CAPTURAR VENTANA
# ==========================================

def capturar_ventana(ser, n):

    muestras = []

    while len(muestras) < n:

        linea = ser.readline().decode(
            'utf-8', errors='ignore'
        ).strip()

        try:
            valor = float(linea)
            muestras.append(valor)

        except ValueError:
            continue

    return np.array(muestras)


# ==========================================
# 2. LIMPIAR VENTANA
# ==========================================

def limpiar(ventana):

    datos = pd.Series(ventana)

    datos = datos[
        (datos > 0) & (datos <= 400)
    ]

    filtrado = datos.rolling(
        window=5,
        center=True
    ).mean()

    datos_limpios = datos[filtrado.notna()]

    return datos_limpios.to_numpy()


# ==========================================
# 3. CALCULAR CARACTERISTICAS
# ==========================================

def calcular_features(ventana):

    x = np.asarray(ventana, dtype=float)

    if len(x) < 2:
        raise ValueError("Ventana insuficiente")

    media = x.mean()
    desv = x.std()
    minimo = x.min()
    maximo = x.max()
    rango = maximo - minimo
    energia = np.sum(x ** 2)
    duracion = np.sum(np.abs(x) > UMBRAL)

    espectro = np.abs(np.fft.rfft(x))[1:]

    frecuencias = np.fft.rfftfreq(
        len(x), 1 / FS
    )[1:]

    if len(espectro) > 0:
        f_dominante = frecuencias[
            np.argmax(espectro)
        ]
    else:
        f_dominante = 0

    if np.sum(espectro) > 0:
        centroide = np.sum(
            frecuencias * espectro
        ) / np.sum(espectro)
    else:
        centroide = 0

    energia_espectral = np.sum(espectro ** 2)

    banda_baja = np.sum(
        espectro[
            (frecuencias >= 0) &
            (frecuencias < 10)
        ] ** 2
    )

    banda_media = np.sum(
        espectro[
            (frecuencias >= 10) &
            (frecuencias < 25)
        ] ** 2
    )

    banda_alta = np.sum(
        espectro[
            (frecuencias >= 25) &
            (frecuencias <= 50)
        ] ** 2
    )

    return {
        'media': media,
        'desv': desv,
        'minimo': minimo,
        'maximo': maximo,
        'rango': rango,
        'energia': energia,
        'duracion': duracion,
        'f_dominante': f_dominante,
        'centroide': centroide,
        'energia_espectral': energia_espectral,
        'banda_baja': banda_baja,
        'banda_media': banda_media,
        'banda_alta': banda_alta
    }


# ==========================================
# ORDENES PARA ARDUINO
# ==========================================

ordenes = {
    'tapado': b'A',
    'mal_tapado': b'B',
    'no_tapado': b'C',
    'rechazo': b'R'
}


# ==========================================
# CONECTAR CON ARDUINO
# ==========================================

print("======================================")
print(" SISTEMA DE CONTROL CON ANOMALIAS")
print("======================================")

ser = serial.Serial(
    PUERTO,
    BAUDIOS,
    timeout=1
)

time.sleep(2)

print("Arduino conectado.")
print("Detector de anomalias cargado.")
print("Clasificador cargado.")
print("Confianza minima:", CONFIANZA_MINIMA)
print("Umbral de anomalias:", umbral_det)
print("Sistema en funcionamiento.")
print("Presiona Ctrl+C para detener.")


# ==========================================
# BUCLE PRINCIPAL
# ==========================================

try:

    while True:

        print("\nCapturando pieza...")

        # 1. CAPTURAR
        ventana = capturar_ventana(
            ser, N_MUESTRAS
        )

        # 2. LIMPIAR
        ventana = limpiar(ventana)

        if len(ventana) < 2:
            print("Lecturas insuficientes.")
            ser.write(b'0')
            ser.flush()
            continue

        # 3. CALCULAR CARACTERISTICAS
        f = calcular_features(ventana)

        # ==================================
        # 4. DETECTAR ANOMALIAS PRIMERO
        # ==================================

        X_det = pd.DataFrame([f])[columnas_det]

        X_det_esc = escalador_det.transform(X_det)

        reconstruido = autoencoder.predict(
            X_det_esc,
            verbose=0
        )

        error = np.mean(
            (X_det_esc - reconstruido) ** 2
        )

        print("Error de reconstruccion:", round(error, 4))

        # Si es anomala, rechazar y no clasificar
        if error > umbral_det:

            print("ANOMALIA DETECTADA")
            print("La pieza sera rechazada.")

            ser.write(ordenes['rechazo'])
            ser.flush()

            time.sleep(0.5)

            ser.write(b'0')
            ser.flush()

            continue

        print("Pieza normal. Continuando con clasificacion.")

        # ==================================
        # 5. CLASIFICAR
        # ==================================

        X_cla = pd.DataFrame([f])[columnas]

        X_cla_esc = escalador.transform(X_cla)

        probabilidades = modelo.predict_proba(
            X_cla_esc
        )[0]

        confianza = probabilidades.max()

        indice = probabilidades.argmax()

        etiqueta = modelo.classes_[indice]

        # ==================================
        # 6. REVISAR CONFIANZA
        # ==================================

        if confianza < CONFIANZA_MINIMA:

            print("CLASIFICACION DUDOSA")
            print("Clase probable:", etiqueta)
            print("Confianza:", f"{confianza:.0%}")
            print("Pieza rechazada.")

            ser.write(ordenes['rechazo'])
            ser.flush()

        else:

            print("Clasificacion:", etiqueta)
            print("Confianza:", f"{confianza:.0%}")

            if etiqueta in ordenes:

                ser.write(ordenes[etiqueta])
                ser.flush()

                print("Orden enviada:", ordenes[etiqueta].decode())

            else:

                print("Clase desconocida. Rechazando pieza.")

                ser.write(ordenes['rechazo'])
                ser.flush()

        # Regresar a reposo
        time.sleep(0.5)

        ser.write(b'0')
        ser.flush()


except KeyboardInterrupt:

    print("\nSistema detenido.")

finally:

    ser.write(b'0')
    ser.close()

    print("Puerto serial cerrado.")
