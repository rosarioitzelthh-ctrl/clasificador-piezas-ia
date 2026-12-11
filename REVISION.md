# Retroalimentacion

Esto lo llena tu asesor despues de cada revision de avances (semanas 9, 14 y
17). Lo ves haciendo un `git pull` normal de tu repositorio. No lo edites:
crece con una seccion nueva en cada revision, las anteriores no se borran.

Los niveles son los de la rubrica de `evaluacion/individual`: **Excelente**,
**Bueno**, **Suficiente**, **Insuficiente**.

Evidencias, en este curso, es tu codigo en `codigo/`, tus datos en `datos/`,
tus figuras en `figuras/` y la demo del bucle de control.

---

### Nota rápida (2026-09-14)
Tu `sensor.ino.txt` quedó con doble extensión (`.ino.txt` en vez de `.ino`). El Arduino IDE necesita que el archivo termine en `.ino` y se llame igual que su carpeta, así que esto te va a estorbar el día de hardware. Corrígelo antes de la próxima sesión. (El truco de meter un `.txt` para que Git suba las carpetas vacías `datos/` y `figuras/` sí está bien pensado, solo cuida que no se te haya ido también al `.ino`.)

### Nota rápida (2026-09-14) - s02
El `sensor.ino.txt` con doble extensión que te comenté la semana pasada sigue igual, y ahora se agregó otra copia en `codigo/codigo_arduino/codigo_arduino.ino`. El archivo que el curso espera es `codigo/sensor.ino`, tal cual, sin extensión doble ni subcarpeta. Vale la pena resolverlo antes del día de hardware, porque el Arduino IDE necesita ese nombre exacto para poder abrirlo.

### Nota rápida (2026-09-14) - s03
El problema de `sensor.ino.txt` con doble extensión que se comentó hace dos semanas sigue sin resolverse, y ahora hay dos copias distintas (`codigo/sensor.ino.txt` y `codigo/codigo_arduino/codigo_arduino.ino`), ninguna en la ruta que espera el curso (`codigo/sensor.ino`). El resto de la semana 3 va bien: datos balanceados (10/10/10 en `tapado`/`mal_tapado`/`no_tapado`, aunque todavía por debajo del mínimo de 30 por clase). Vale la pena resolver el nombre del archivo ya, antes del día de hardware.

### Nota rápida (2026-09-21) - s05
No veo commits de la semana 05 (`s05 bloque 1`/`s05 bloque 2`). Si tuviste un problema, cuéntamelo para que quede en la bitácora.

### Nota rápida (2026-10-19) - s07
Muy bien: 90 ventanas balanceadas, exactitud de 0.74 reportada con su matriz, y la lectura es concreta (de 8 `tapado` solo acertó 2; `mal_tapado` y `no_tapado` sin errores). Eso es justo lo que la guía pedía. El siguiente paso natural es la autopsia: toma dos o tres de esos `tapado` mal clasificados, búscalos por su `ventana` en `datos_limpios.csv`, grafícalos junto a uno bien clasificado y escribe si tú los habrías distinguido a ojo. Detalle menor: en el bloque 1 dices 72/18, pero tu código usa `test_size=0.25` y partió 67/23; deja el mismo número en los dos lados.

## Revision 2 (semana 14)

| Instrumento | Peso | Nivel |
|---|---|---|
| Evidencias | 50% | Bueno |
| BITACORA.md | 30% | Excelente |
| Preguntas | 20% | 100.00 |

### Evidencias

Semanas 10 a 12 completas: PCA (68.74%), K-Means, DBSCAN con `eps = 2.5` (6 de 6 simuladas como ruido), y el autoencoder con `detector.pkl` y `anomalias.png` (umbral 7.3518, 6 de 6, 2 falsas alarmas de 27).

La semana 13 tiene el código: `control.py` con el detector y la confianza, y tu `codigo/control.ino` con el caso `R`. Que esté en `codigo/` y no en `codigo/control/` está bien. Lo que falta es la evidencia de que corre (video o captura de terminal con un rechazo), y que el percentil 95 esté justificado con tus números. Por eso el nivel es "bueno".

### BITACORA.md

Semanas 10 a 13 con todas las tablas llenas con tus números: tabla cruzada, `eps`, detección y acciones. Detalles: el bloque 2 de la semana 11 está repetido, y en la semana 10 nombras los atípicos (ventanas 0, 30 y 5) pero no graficaste su señal.

### Preguntas

Las dos bien: qué es el error de reconstrucción, y si tuviste falsas alarmas seguidas en vivo y qué las causaba, con tus números.

### Autoevaluacion entre pares (proyecto integrador)

Tomé tu autoevaluación de `EVALUACION.csv`.

### Para la siguiente revision

Esta fue la última revisión del semestre. Si sigues con el sistema: un video o una captura de un rechazo, y la justificación del percentil con la tabla de 90, 95 y 99.

### Calificacion final

| Rubro | Peso | Calificación |
|---|---|---|
| **Prácticas** | **35%** | **92.64** |
| Revisión 1 (semana 9) | 33% | 88.00 |
| Revisión 1: evidencias | 50% | 100.00 |
| Revisión 1: bitácora | 30% | 100.00 |
| Revisión 1: preguntas | 20% | 40.00 |
| Revisión 2 (semana 14) | 34% | 90.00 |
| Revisión 2: evidencias | 50% | 80.00 |
| Revisión 2: bitácora | 30% | 100.00 |
| Revisión 2: preguntas | 20% | 100.00 |
| Revisión 3 (semana 17) | 33% | 100.00 |
| **Proyecto integrador** | **35%** | **94.50** |
| Revisión 1 (semana 9) | 33% | 94.33 |
| Revisión 1: evidencias | 45% | 100.00 |
| Revisión 1: bitácora | 25% | 100.00 |
| Revisión 1: preguntas | 20% | 72.50 |
| Revisión 1: autoevaluación | 10% | 98.33 |
| Revisión 2 (semana 14) | 34% | 89.33 |
| Revisión 2: evidencias | 45% | 100.00 |
| Revisión 2: bitácora | 25% | 80.00 |
| Revisión 2: preguntas | 20% | 72.50 |
| Revisión 2: autoevaluación | 10% | 98.33 |
| Revisión 3 (semana 17) | 33% | 100.00 |
| Proyecto final de carrera | 20% | 95.00 |
| Actividades integradoras | 5% | 100.00 |
| Asistencia | 5% | 100.00 |
| Maqueta del integrador | | +3.00 |
| **Final** | | **97.50** |

```
Final = 0.35 * Prácticas + 0.35 * Proyecto integrador
      + 0.20 * Proyecto final de carrera
      + 0.05 * Actividades integradoras + 0.05 * Asistencia
      + Maqueta del integrador
(la calificación final no pasa de 100)

Final = 0.35 * 92.64 + 0.35 * 94.50 + 0.20 * 95.00 + 0.05 * 100.00 + 0.05 * 100.00 + 3.00
      = 94.50 + 3.00
      = 97.50
```
