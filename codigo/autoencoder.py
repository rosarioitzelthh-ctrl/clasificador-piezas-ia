
import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPRegressor
from sklearn.model_selection import train_test_split


# ==========================================
# RUTAS
# ==========================================

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RUTA_FEATURES = os.path.join(BASE, "datos", "features.csv")
RUTA_ANOMALIAS = os.path.join(BASE, "datos", "anomalias.csv")
RUTA_MODELO = os.path.join(BASE, "detector.pkl")
RUTA_FIGURA = os.path.join(BASE, "figuras", "anomalias.png")

os.makedirs(os.path.join(BASE, "figuras"), exist_ok=True)


# ==========================================
# CONFIGURACIÓN
# ==========================================

FS = 100.0
UMBRAL_DURACION = 5

COLUMNAS = [
    "media", "desv", "minimo", "maximo", "rango",
    "energia", "duracion", "f_dominante", "centroide",
    "energia_espectral", "banda_baja", "banda_media",
    "banda_alta"
]


# ==========================================
# CALCULAR CARACTERÍSTICAS DE LAS ANOMALÍAS
# ==========================================

def calcular_caracteristicas(datos):

    resultados = []

    for ventana, grupo in datos.groupby("ventana"):

        x = grupo["valor"].values.astype(float)

        media = np.mean(x)
        desv = np.std(x)
        minimo = np.min(x)
        maximo = np.max(x)
        rango = maximo - minimo
        energia = np.sum(x ** 2)
        duracion = np.sum(np.abs(x) > UMBRAL_DURACION)

        espectro = np.abs(np.fft.rfft(x))[1:]
        frecuencias = np.fft.rfftfreq(len(x), 1 / FS)[1:]

        if len(espectro) > 0 and np.sum(espectro) > 0:
            f_dominante = frecuencias[np.argmax(espectro)]
            centroide = np.sum(frecuencias * espectro) / np.sum(espectro)
        else:
            f_dominante = 0
            centroide = 0

        energia_espectral = np.sum(espectro ** 2)

        banda_baja = np.sum(espectro[frecuencias < 10] ** 2)
        banda_media = np.sum(
            espectro[(frecuencias >= 10) & (frecuencias < 30)] ** 2
        )
        banda_alta = np.sum(espectro[frecuencias >= 30] ** 2)

        resultados.append({
            "ventana": ventana,
            "media": media,
            "desv": desv,
            "minimo": minimo,
            "maximo": maximo,
            "rango": rango,
            "energia": energia,
            "duracion": duracion,
            "f_dominante": f_dominante,
            "centroide": centroide,
            "energia_espectral": energia_espectral,
            "banda_baja": banda_baja,
            "banda_media": banda_media,
            "banda_alta": banda_alta
        })

    return pd.DataFrame(resultados)


# ==========================================
# CARGAR DATOS NORMALES
# ==========================================

print("\n========================================")
print("       ENTRENAMIENTO DEL AUTOENCODER")
print("========================================")

datos = pd.read_csv(RUTA_FEATURES)

X = datos[COLUMNAS].copy()

print("Ventanas normales:", len(X))
print("Características:", len(COLUMNAS))


# ==========================================
# SEPARAR ENTRENAMIENTO Y VALIDACIÓN
# ==========================================

X_train, X_val = train_test_split(
    X,
    test_size=0.30,
    random_state=42
)


# ==========================================
# ESCALAR LOS DATOS
# ==========================================

escalador = StandardScaler()

X_train_esc = escalador.fit_transform(X_train)
X_val_esc = escalador.transform(X_val)


# ==========================================
# CREAR Y ENTRENAR AUTOENCODER
# ==========================================

autoencoder = MLPRegressor(
    hidden_layer_sizes=(4, 2, 4),
    activation="relu",
    max_iter=5000,
    random_state=42
)

autoencoder.fit(X_train_esc, X_train_esc)


# ==========================================
# ERROR DE RECONSTRUCCIÓN
# ==========================================

def calcular_error(modelo, datos):

    reconstruccion = modelo.predict(datos)

    errores = np.mean(
        (datos - reconstruccion) ** 2,
        axis=1
    )

    return errores


errores_normales = calcular_error(autoencoder, X_val_esc)


# ==========================================
# CALCULAR UMBRAL
# ==========================================

umbral = np.percentile(errores_normales, 95)

print("\nUmbral de detección:", umbral)


# ==========================================
# GUARDAR MODELO
# ==========================================

detector = {
    "autoencoder": autoencoder,
    "escalador": escalador,
    "umbral": umbral,
    "columnas": COLUMNAS
}

joblib.dump(detector, RUTA_MODELO)

print("\nModelo guardado en:", RUTA_MODELO)


# ==========================================
# CARGAR Y PROCESAR ANOMALÍAS
# ==========================================

if not os.path.exists(RUTA_ANOMALIAS):
    raise FileNotFoundError(
        "No se encontró datos/anomalias.csv. "
        "Verifica que el archivo exista."
    )

datos_anomalias = pd.read_csv(RUTA_ANOMALIAS)

features_anomalias = calcular_caracteristicas(datos_anomalias)

X_anomalias = features_anomalias[COLUMNAS]

X_anomalias_esc = escalador.transform(X_anomalias)

errores_anomalias = calcular_error(
    autoencoder,
    X_anomalias_esc
)


# ==========================================
# RESULTADOS
# ==========================================

detectadas = np.sum(errores_anomalias > umbral)
falsas_alarmas = np.sum(errores_normales > umbral)

print("\n========================================")
print("          RESULTADOS")
print("========================================")

print("Anomalías detectadas:",
      detectadas, "de", len(errores_anomalias))

print("Falsas alarmas:",
      falsas_alarmas, "de", len(errores_normales))


# ==========================================
# GRÁFICA DE ERRORES
# ==========================================

plt.figure(figsize=(10, 6))

plt.hist(
    errores_normales,
    bins=15,
    alpha=0.6,
    label="Datos normales"
)

plt.hist(
    errores_anomalias,
    bins=15,
    alpha=0.6,
    label="Datos simulados"
)

plt.axvline(
    umbral,
    linestyle="--",
    label="Umbral"
)

plt.xlabel("Error de reconstrucción")
plt.ylabel("Cantidad de ventanas")
plt.title("Detección de anomalías con Autoencoder")
plt.legend()
plt.grid(alpha=0.3)

plt.savefig(RUTA_FIGURA, dpi=150, bbox_inches="tight")
plt.close()

print("\nGráfica guardada en:", RUTA_FIGURA)

print("\nProceso terminado.")
