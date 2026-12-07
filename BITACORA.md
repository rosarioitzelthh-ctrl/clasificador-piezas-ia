# Bitácora del proyecto

## Semana 1 - Encuadre y configuración del entorno

### Antes de la clase

He logrado hacer push a GitHub desde el CMD, lo cual yo no sabía xd.

Se creó el repositorio del proyecto en GitHub y se organizó su estructura con las carpetas necesarias para guardar lo que vamos a hacer durante las clases.

También se configuró todo para tener listo el entorno y las librerías que vamos a utilizar.

Este es el procedimiento que sigo para hacer un push:

* Primero edito mi archivo.
* Luego hago `git add .`
* Después hago `git commit`.
* Finalmente hago `git push`.

### Preguntas

**1. ¿Cuál es la diferencia entre programar la regla y aprender la regla?**

Cuando programo una regla, yo le digo directamente al programa qué tiene que hacer.

Por ejemplo, si quiero que un ventilador se encienda cuando haga mucho calor, puedo decirle que cuando la temperatura pase de cierto número, encienda el ventilador.

**2. ¿Cuál es tu dominio y cuáles son tus tres tipos de pieza?**

Mi proyecto será para clasificar el estado de una botella. Se clasificará si la tapa está bien puesta, está mal puesta o no tiene tapa.

Mis tres tipos de pieza serán:

* tapado
* mal_tapado
* no_tapado

**3. Describe el bucle de control de tu sistema: qué mide tu sensor, qué tiene que decidir el modelo y qué haría el actuador con cada uno de tus tres tipos.**

Mi sensor medirá la distancia entre el sensor y la botella mediante ondas ultrasónicas.

El modelo tendrá que decidir si la botella está tapada, mal tapada o no tiene tapa.

Cuando la botella esté bien tapada, no se realizaría ninguna acción. Si está mal tapada o no tiene tapa, el sistema podría separar la botella para revisarla.

---

# Semana 2 - Lectura del sensor

### 1. ¿Qué sensor vas a usar y qué tipo de salida tiene?

Voy a utilizar un sensor ultrasónico **HC-SR04**.

El sensor mide la distancia que hay entre él y la pieza, y entrega un valor en centímetros.

### 2. Tres líneas de ejemplo tal como se van a ver saliendo de tu Arduino

```text
24.52
24.31
23.87
```

Estos valores representan la distancia aproximada entre el sensor y la pieza.

### 3. ¿Por qué el Arduino no puede mandar `Serial.println("Leyendo...")`?

Esto se debe a que Python espera recibir números para poder trabajar con los datos del sensor.

Si Arduino manda palabras junto con las lecturas, Python podría tener problemas al intentar convertirlas en números.

---

# Semana 3 - Recolección de datos etiquetados

### Bloque 1

**1. ¿Cuánto tarda tu pieza en cruzar frente al sensor?**

Aproximadamente 5 segundos.

**2. Con ese tiempo, ¿qué `delay()` eliges para tener al menos 20 muestras del evento?**

Elegí un `delay(100)`, porque se toma una muestra cada 0.1 segundos. En aproximadamente 2 segundos tendría unas 20 muestras.

**3. ¿Cuántas muestras te da eso mientras la pieza pasa?**

Aproximadamente 20 muestras.

---

### Mis datos

**1. Columnas de mi `datos.csv`**

| Columna  | ¿Qué guarda?                                            |
| -------- | ------------------------------------------------------- |
| ventana  | El número de la pasada o evento que registró el sensor. |
| t        | El número de muestra dentro de esa ventana.             |
| valor    | La distancia que obtiene el sensor en centímetros.      |
| etiqueta | Indica si la pieza está tapada, mal tapada o no tapada. |

**2. Mis tres etiquetas**

Mis tres etiquetas serán:

* `tapado`
* `mal_tapado`
* `no_tapado`

Las escribiré en minúsculas y sin acentos para evitar problemas con el archivo.

**3. Cinco filas de ejemplo de mi tabla**

```text
ventana,t,valor,etiqueta
0,0,24.52,tapado
0,1,24.48,tapado
0,2,24.51,tapado
1,0,20.31,mal_tapado
1,1,20.15,mal_tapado
```

---

## Bloque 2 - Protocolo de recolección

### 1. ¿Cuántas ventanas por clase?

Voy a capturar 30 ventanas por cada clase, teniendo un total de 90 ventanas.

Mis tres clases serán:

* `mal_tapado`
* `no_tapado`
* `tapado`

### 2. Orden de las pasadas

Voy a alternar las clases para que los datos queden repartidos durante toda la captura:

**tapado → mal_tapado → no_tapado → tapado → mal_tapado → no_tapado**

Y repetiré este orden hasta completar las 30 ventanas de cada clase.

### 3. ¿Cómo voy a mantener pareja la velocidad?

Para que la velocidad sea lo más parecida posible, voy a marcar con cinta en la mesa el punto donde empieza y termina el recorrido.

La pieza recorrerá aproximadamente 20 cm y trataré de hacer cada pasada en aproximadamente 2 segundos.

También voy a intentar mantener el mismo movimiento y no cambiar la velocidad dependiendo de la clase de pieza.

### 4. Distancia del sensor

Voy a colocar el sensor HC-SR04 en una posición fija y la pieza pasará aproximadamente a 5 cm del sensor.

Voy a marcar la posición para que todas las piezas pasen por el mismo lugar.

El sensor permanecerá fijo durante toda la captura para evitar que la distancia cambie entre una prueba y otra.

---

# Semana 4 - Limpieza y normalización de señales

#### 1. ¿Qué tipo de ruido ves en tu señal y de dónde crees que viene?

Se observan variaciones y algunos cambios repentinos en las lecturas del sensor. Considero que este ruido puede venir de pequeñas variaciones en la posición de la botella, del movimiento que pueda tener a causa del pulso de mi mano y de cambios en la distancia que detecta el sensor ultrasónico. También pueden existir pequeñas variaciones propias de las lecturas del sensor.

#### 2. ¿Qué rango físico tiene tu sensor y qué valores estás descartando por imposibles?

El sensor ultrasónico HC-SR04 tiene un rango aproximado de 2 a 400 cm. Por eso, en la limpieza se descartan los valores menores o iguales a 0 y los valores mayores a 400 cm, ya que están fuera del rango físico que puede medir el sensor.

#### 3. ¿Qué tamaño de filtro elegiste y por qué, en relación con la duración de tu evento?

Se eligió un filtro de media móvil de 5 muestras. Se escogió este tamaño porque permite reducir pequeñas variaciones y ruido sin modificar demasiado la forma de la señal. Como cada ventana contiene 200 muestras, el filtro de 5 muestras es pequeño en comparación con la duración completa del evento y permite conservar los cambios importantes de la señal.
## Bloque 2

### Resultados de la limpieza

#### 1. ¿Cuánto se movió tu línea base entre la primera y la última ventana de la sesión?

La línea base se calculó utilizando el promedio de las primeras muestras de cada ventana. Al comparar la primera y la última ventana se observa que existe un cambio en la línea base, por lo que fue necesario corregirla antes de realizar la normalización.

El movimiento de la línea base fue de **32.83 cm** entre la primera y la última ventana.

#### 2. ¿Qué normalización elegiste y por qué?

Se utilizó una normalización Min-Max. Se eligió porque permite llevar los valores de cada ventana a un rango entre 0 y 1. Esto facilita la comparación entre las diferentes ventanas y evita que las diferencias de escala afecten demasiado al clasificador.

#### 3. Al comparar antes y después: ¿se parecen más entre sí las ventanas de una misma clase?

Después de aplicar el filtrado, la corrección de la línea base y la normalización, las señales presentan menos variaciones causadas por el ruido y son más fáciles de comparar. Las ventanas de una misma clase muestran un comportamiento más parecido que antes de realizar la limpieza, aunque todavía existen algunas diferencias debido a las lecturas del sensor y a la posición de la botella.

## Semana 5 - Características en el dominio del tiempo

### Bloque 1: Selección de características

Para esta semana elegí algunas características que pueden ayudar a diferenciar los tres estados de las tapas: `tapado`, `mal_tapado` y `no_tapado`.

| Característica | Por qué debería distinguir mis clases |
|---|---|
| **Media** | Me puede ayudar a conocer cuál fue el valor promedio de la distancia durante la medición. |
| **Desviación estándar** | Puede mostrar qué tanto cambió la señal mientras la pieza estaba frente al sensor. |
| **Mínimo** | Puede indicar qué tan cerca llegó la pieza al sensor. |
| **Máximo** | Me permite conocer cuál fue la distancia más grande registrada durante la ventana. |
| **Rango** | Puede mostrar qué tanto cambió la distancia entre el valor más pequeño y el más grande. |
| **Energía** | Resume los cambios que tuvo la señal durante toda la ventana. |
| **Duración** | Puede ayudar a saber cuánto tiempo estuvo la pieza frente al sensor. |

### Mi predicción

Creo que la característica que puede ser más útil será el **rango**, porque puede mostrar qué tanto cambia la distancia cuando la tapa está bien puesta, floja o no está puesta.

La característica que creo que puede ser menos útil es el **máximo**, porque puede tener valores parecidos entre algunas piezas y también puede cambiar dependiendo de la posición de la pieza frente al sensor.


### Bloque 2: `features.py` y la tabla final

En este bloque trabajamos con el archivo `datos_limpios.csv` para obtener características de cada ventana. El programa agrupa las muestras por ventana y calcula diferentes valores para resumir cada una de ellas.

Las características que obtuvimos fueron la **media, desviación, mínimo, máximo, rango, energía y duración**. También conservamos la columna `ventana`, ya que sirve para saber de qué señal salió cada registro y poder identificar alguna muestra posteriormente.

### 1. ¿Cuántas filas y columnas tiene `features.csv` y por qué?

El archivo `features.csv` quedó con **91 filas y 9 columnas**.

Las filas corresponden a cada ventana que teníamos registrada, por lo que hay una fila por cada pasada o muestra completa de una pieza. Las columnas corresponden a la ventana, las características calculadas y la etiqueta de cada clase.

### 2. ¿Qué par de características separa mejor las clases?

Realizamos diferentes gráficas de dispersión utilizando distintos pares de características para comparar las tres clases.

El par que mejor separa las clases fue **rango_vs_duracion**, ya que en la gráfica se pueden observar las tres clases con una separación más clara entre sus puntos.

También realizamos otras dos combinaciones para comprobar si existía una mejor separación. Esto nos permitió comparar visualmente las características antes de continuar con el clasificador.

### 3. ¿Hay dos clases que se encimen?

Al revisar las gráficas, se puede observar que **minimo_vs_rango y desv_vs_energia** son las graficas que no se estan encimando del todo, pero si estan muy juntos los puntos y es mas difcil diferenciar los datos.

Si existe un poco de encimamiento, esto significa que algunas ventanas tienen características parecidas aunque pertenezcan a clases diferentes. Por ahora, podemos continuar con estas características y posteriormente comprobar qué tan bien funciona el clasificador.

### Conclusión

En este bloque convertimos las señales de cada ventana en una tabla de características que será más fácil de utilizar para entrenar el modelo. También comparamos diferentes pares de características mediante gráficas para observar cuáles ayudan más a diferenciar las clases.


#   Semana 6 - Características en el dominio de la frecuencia (U2)

#### Bloque 1: Mirar una señal en frecuencia

1. **Frecuencia de muestreo**

En nuestro proyecto estamos tomando aproximadamente **100 muestras por segundo (100 Hz)**. Esto se debe principalmente al `delay(10)` que tenemos en el código del sensor, que representa aproximadamente 10 ms entre muestras.

2. **Frecuencia de Nyquist**

La frecuencia de Nyquist es de **50 Hz**, ya que corresponde a la mitad de nuestra frecuencia de muestreo:

**100 Hz / 2 = 50 Hz**

Esto significa que nuestra señal puede representar frecuencias de hasta aproximadamente 50 Hz. Las frecuencias mayores no se pueden detectar correctamente y pueden provocar aliasing.

3. **Resolución en frecuencia**

Cada ventana que utilizamos tiene **200 muestras**. Por lo tanto, la resolución en frecuencia es:

**100 Hz / 200 = 0.5 Hz**

Esto significa que podemos distinguir cambios en frecuencia aproximadamente cada **0.5 Hz**.

4. **Predicción**

Creo que nuestras clases podrían presentar algunas diferencias en frecuencia, pero no espero que sean demasiado grandes. Nuestro sensor ultrasónico mide la distancia y las diferencias entre las piezas principalmente cambian la forma y el nivel de la señal. Por eso pienso que las características que obtuvimos en el dominio del tiempo podrían ser más útiles, aunque la frecuencia nos puede ayudar a encontrar diferencias que no se notan fácilmente en la gráfica normal.

###  Bloque 2: FFT y características de las señales

**1. ¿Cuál es la frecuencia dominante que observas y qué sentido físico tiene?**

Al ver la gráfica, la mayor parte de la señal se encuentra en las frecuencias bajas. Esto tiene sentido porque el sensor está midiendo la distancia de las botellas y los cambios no ocurren tan rápido. El punto más alto de la gráfica representa la frecuencia que aparece más en la señal.

**2. ¿Las características de frecuencia ayudan a separar las clases? ¿Qué observas en la gráfica?**

Sí ayudan un poco, pero no separan completamente las tres clases. En la gráfica se pueden notar algunas diferencias entre las señales, aunque en algunas partes se parecen bastante. Por eso creo que estas características pueden servir como apoyo, pero no serían suficientes por sí solas para distinguir si la tapa está bien puesta, floja o si no tiene tapa.

**3. ¿Conservarías o eliminarías las características de frecuencia? ¿Por qué?**

Yo las conservaría porque pueden aportar información que no se veía tan claramente con las características anteriores. Aunque no separan completamente las clases, pueden servir junto con las demás características para que el programa tenga más información al momento de identificar cada tipo de tapa.


# Semana 7 - Entrenamiento del clasificador (U2)

### Antes de la clase

### Bloque 1: Qué significa entrenar

**1. ¿Con cuántos ejemplos voy a entrenar y con cuántos a probar?**

Tengo 90 ejemplos en total, ya que junté 30 ventanas de cada clase: `tapado`, `mal_tapado` y `no_tapado`.

De esos 90 ejemplos, utilicé **67 para entrenar el modelo** y **23 para probar qué tan bien funcionaba**, aproximadamente el 75% para entrenamiento y el 25% para prueba.

---

**2. ¿Qué algoritmo elijo para empezar y por qué?**

Voy a empezar con el **árbol de decisión**, porque se me hace más fácil de entender. La idea es que el programa vaya tomando decisiones según las características de cada pieza hasta decidir si está `tapado`, `mal_tapado` o `no_tapado`.
También me gusta esta opción porque puedo revisar las decisiones que tomó y entender un poco mejor cómo llegó a su resultado.

---

**3. ¿Por qué un modelo que acierta 100% en los datos de entrenamiento puede ser inútil?**
Porque puede aprenderse de memoria los ejemplos que ya conoce, pero eso no quiere decir que pueda reconocer piezas nuevas correctamente.
Por ejemplo, puede acertar todas las piezas que usé para enseñarle, pero cuando le dé una pieza que nunca había visto puede equivocarse.
Por eso voy a guardar algunos ejemplos aparte para probarlo y comprobar si realmente aprendió a distinguir entre las tres clases.


### Bloque 2: Entrenar el clasificador

En esta parte utilicé los datos que había preparado anteriormente para que el programa aprendiera a reconocer las tres clases: `tapado`, `mal_tapado` y `no_tapado`.
El programa utilizó 67 ejemplos para aprender y dejó 23 ejemplos aparte para comprobar qué tan bien funcionaba.

**1. Exactitud del modelo**

La exactitud que obtuve fue de **73.91%**.
Esto quiere decir que el modelo logró reconocer correctamente la mayoría de los ejemplos que no había utilizado para aprender.

**2. ¿Qué clases se confunden más?**

Al revisar la matriz de confusión, pude ver que la clase que más problemas tuvo fue `tapado`.
De los 8 ejemplos de `tapado`, solamente reconoció correctamente 2. Los otros 6 los confundió: 3 los marcó como `mal_tapado` y 3 como `no_tapado`.
En cambio, los 7 ejemplos de `mal_tapado` y los 8 de `no_tapado` fueron reconocidos correctamente.
Por lo tanto, la mayor dificultad del modelo está en distinguir `tapado` de las otras dos clases.

**3. ¿Coincidió con lo que había pensado anteriormente?**

Sí, en parte coincidió con lo que había observado en las gráficas de la semana anterior. Ya había notado que algunos grupos de datos estaban más juntos y podían confundirse.
El resultado me ayudó a comprobar que `tapado` es la clase que más se parece a las otras para el modelo. Esto significa que todavía hay cosas que se pueden mejorar para que pueda distinguir mejor las tres clases.


# Semana 8 - Redes neuronales y comparación de modelos (U2)

### Antes de la clase

### Bloque 1: La red neuronal como clasificador

**1. ¿Qué modelos comparé y qué resultados obtuve?**

En esta actividad comparé el modelo K-NN que había hecho en la semana 7 con dos redes neuronales, una de 10 neuronas y otra de 50. Para hacer la comparación utilicé los mismos 90 ejemplos que tenía preparados, con 30 de cada clase: `tapado`, `mal_tapado` y `no_tapado`.

El programa utilizó 67 ejemplos para aprender y dejó 23 para comprobar qué tan bien funcionaba cada modelo.

Los resultados que obtuve fueron los siguientes:

| Modelo | Exactitud train | Exactitud test |
|---|---:|---:|
| K-NN de la semana 7 | 77.61% | 73.91% |
| Red de 10 neuronas | 98.51% | 78.26% |
| Red de 50 neuronas | 100.00% | 82.61% |

**2. ¿Qué modelo elijo para mi proyecto y por qué?**

Por los resultados que obtuve, elegiría la red neuronal de 50 neuronas, porque fue la que tuvo el mejor resultado al probarla con los datos que no utilizó para aprender, con una exactitud de 82.61%.

El modelo K-NN obtuvo 73.91% y la red de 10 neuronas obtuvo 78.26%. Por eso, la red de 50 neuronas parece ser la mejor opción de las tres que probé. Sin embargo, todavía necesito comprobar cómo funciona con nuevas lecturas del sensor antes de utilizarla en el proyecto completo.

**3. ¿Por qué una red neuronal no siempre gana?**

Una red neuronal no siempre obtiene mejores resultados porque necesita suficientes ejemplos para aprender correctamente. En mi caso, solamente tengo 90 ejemplos, por lo que todavía puede equivocarse al reconocer piezas nuevas.

También observé que la red de 50 neuronas obtuvo 100% en el entrenamiento, pero bajó a 82.61% en las pruebas. Esto significa que reconoció todos los ejemplos que utilizó para aprender, pero no logró reconocer correctamente todos los ejemplos que se dejaron aparte.

Con esta actividad entendí que no siempre gana el modelo más complicado. Lo importante es comparar los resultados y elegir el que funcione mejor para el proyecto, tomando en cuenta que todavía se pueden mejorar los datos y las pruebas.

## Semana 8 – Bloque 2: Cerrar el bucle

### Tabla de acciones

| Carácter | Clase | Acción del actuador | ¿Por qué tiene sentido en el proyecto? |
|---|---|---|---|
| A | tapado | Encender la lámpara verde del PLC. | Indica que la pieza está correctamente tapada y puede continuar. |
| B | mal_tapado | Encender la lámpara amarilla del PLC. | Indica que la pieza tiene un problema y necesita revisión. |
| C | no_tapado | Encender la lámpara roja del PLC. | Indica que la pieza no tiene tapa y debe identificarse como defectuosa. |
| 0 | Reposo | Apagar las lámparas. | Indica que el sistema está en reposo y no hay una clasificación activa. |

### Comunicación y funcionamiento

Se utiliza una placa Arduino UNO conectada a la computadora mediante el puerto serial COM4, con una velocidad de comunicación de 115200 baudios.

El sensor ultrasónico HC-SR04 está conectado a los pines TRIG 9 y ECHO 10. Arduino envía las mediciones de distancia a Python, donde se reciben 200 muestras por ventana.

En Python se utilizan las siguientes funciones:

- `capturar_ventana()`: recibe las muestras del sensor.
- `limpiar()`: elimina los datos incorrectos y prepara las lecturas.
- `calcular_features()`: calcula las características necesarias para la clasificación.

Después, el modelo K-NN identifica el estado de la pieza y Python envía a Arduino el carácter correspondiente: A, B, C o 0.

### Resultado esperado

Completar el ciclo de comunicación para que el sistema pueda recibir las mediciones, clasificar las piezas y enviar una orden de respuesta según el resultado obtenido.
# semana 9 - SE HIZO LA EVALUACIÓN DE LOS COMPAÑEROS DE MI EQUIPO SATISFACTORIAMENTE.
EVALUACIÓN HECHA.

# Semana 10 - Aprendizaje no supervisado y PCA (U3)

### Antes de la clase

### Bloque 1: Aprender sin etiquetas

**1. ¿Cuántas características tiene tu `features.csv` y por qué eso es difícil de visualizar?**

Mi archivo `features.csv` tiene 7 características que describen el comportamiento de cada ventana del sensor. Esto puede ser complicado de visualizar porque no puedo representar todas las características en una sola gráfica. Si quiero compararlas, tendría que hacer varias gráficas diferentes y podría ser más difícil encontrar las diferencias entre los datos.

**2. ¿Qué le pasaría a tu sistema actual si por la banda pasara un objeto que no es ninguna de tus tres clases? ¿Qué respondería tu modelo?**

Si pasara un objeto diferente, como un tornillo o un pedazo de cartón, mi modelo intentaría clasificarlo como una de las tres clases que conoce: `tapado`, `mal_tapado` o `no_tapado`. Esto podría provocar una clasificación incorrecta, porque el modelo solamente fue entrenado para reconocer esos tres tipos de piezas.

**3. Con tus palabras, ¿qué busca PCA?**

PCA busca hacer que los datos sean más fáciles de entender, juntando la información más importante y quitando lo que no es tan necesario. Así podemos hacer gráficas más sencillas y observar mejor las diferencias y semejanzas entre los datos.

### Bloque 2: PCA sobre mi dataset

**1. ¿Qué porcentaje de varianza explican tus dos primeras componentes?**

La primera componente explica el 35.23% y la segunda el 33.51%. Entre las dos conservan el 68.74% de la variación de mis datos.

**2. ¿Tus clases se separan solas en el plano de PCA? ¿Qué significa que sí o que no?**

Al observar la gráfica, pude notar que las tres clases aparecen mezcladas y no se separan completamente. Esto significa que tienen algunas características parecidas y que no es tan fácil diferenciarlas solamente con esta gráfica.

**3. ¿Viste algún punto atípico, cuál ventana era y qué encontraste al graficar su señal?**

Sí, encontré varios puntos alejados del grupo principal. Los más notorios pertenecen a las ventanas 0, 30 y 5, todas de la clase `tapado`. Esto indica que sus datos tienen un comportamiento diferente al de las demás ventanas. Todavía queda pendiente revisar sus señales originales para conocer por qué son tan diferentes.

# Semana 11 - Agrupamiento: K-Means y DBSCAN (U3)

### Antes de la clase

### Bloque 1: K-Means, agrupar por cercanía

**1. Tabla cruzada de los resultados**

Al ejecutar K-Means obtuve la siguiente tabla, donde se muestra cómo se repartieron mis tres clases entre los grupos encontrados:

| Clase original | Grupo 0 | Grupo 1 | Grupo 2 |
|---|---:|---:|---:|
| mal_tapado | 10 | 0 | 20 |
| no_tapado | 6 | 0 | 24 |
| tapado | 10 | 1 | 19 |

**2. ¿K-Means encontró tus clases o no? ¿Qué te dice eso de tu problema?**

K-Means encontró tres grupos, pero no logró separar correctamente mis tres clases. En la tabla se puede observar que los ejemplos de diferentes clases terminaron juntos en los mismos grupos. Esto significa que algunas de mis piezas tienen características parecidas y que no es tan fácil diferenciarlas solamente por sus datos.

**3. Si no las encontró, ¿qué crees que separó en su lugar?**

Creo que el programa agrupó los datos tomando en cuenta qué tan parecidas eran sus lecturas, sin importar si eran `tapado`, `mal_tapado` o `no_tapado`. Por eso, algunas ventanas de diferentes clases terminaron en el mismo grupo. Esto me permite ver que los datos pueden tener semejanzas aunque perten


### Bloque 2: DBSCAN, agrupar por densidad

**1. Tabla de valores de `eps` y resultados**

| eps | Grupos encontrados | Puntos de ruido |
|---:|---:|---:|
| 1.5 | 1 | 33 |
| 2.0 | 1 | 17 |
| 2.5 | 1 | 9 |
| 3.0 | 1 | 8 |
| 3.5 | 1 | 7 |
| 4.0 | 1 | 4 |

Elegí el valor de `eps = 2.5`, porque encontró un grupo y marcó 9 puntos como ruido. Consideré que era una opción adecuada porque no clasificó demasiados datos como ruido y permitió identificar algunos puntos que se encuentran alejados de las zonas con mayor concentración.

**2. ¿Cuántos grupos encontró DBSCAN y coincide con mis tres clases?**

DBSCAN encontró solamente un grupo y no logró separar mis tres clases originales. Esto significa que, utilizando las características de mis datos, encontró una zona principal donde se concentran las lecturas. También identificó 9 puntos como ruido, porque no cumplían con las condiciones necesarias para pertenecer a una zona suficientemente poblada.

**3. ¿Cuántas piezas raras quedaron marcadas como ruido?**

Esta prueba queda pendiente porque todavía falta integrar el archivo `anomalias.csv` con los datos normales. Es necesario realizar esa comparación para conocer cuántas de las piezas raras fueron identificadas como ruido.


### Bloque 2: DBSCAN, agrupar por densidad

**1. Tabla de valores de `eps` y resultados**

Al ejecutar DBSCAN probé diferentes valores de `eps`, manteniendo `min_samples = 5`. Estos fueron los resultados:

| eps | Grupos encontrados | Puntos de ruido |
|---:|---:|---:|
| 1.5 | 1 | 33 |
| 2.0 | 1 | 17 |
| 2.5 | 1 | 9 |
| 3.0 | 1 | 8 |
| 3.5 | 1 | 7 |
| 4.0 | 1 | 4 |

Elegí `eps = 2.5` porque encontró un grupo y marcó 9 datos normales como ruido. Con este valor se pudieron conservar la mayoría de los datos dentro del grupo principal y separar algunos puntos que estaban más alejados.

**2. ¿Cuántos grupos encontró DBSCAN y coincide con mis tres clases?**

Con los datos normales, DBSCAN encontró un solo grupo, por lo que no separó las tres clases originales (`tapado`, `mal_tapado` y `no_tapado`). También marcó 9 datos como ruido.

Esto significa que el algoritmo encontró una zona principal donde se concentran la mayoría de mis datos, pero no logró distinguir las tres clases como lo hace mi clasificación original.

**3. ¿Cuántas piezas raras quedaron marcadas como ruido?**

Para realizar esta prueba se creó un archivo llamado `anomalias.csv`, que contiene 6 ventanas de lecturas simuladas, con 200 muestras cada una. Esto se hizo porque no se contaba con nuevas mediciones del sensor.

Después calculé sus características utilizando las mismas fórmulas de `features.py` y junté esos datos con los registros normales para analizarlos con DBSCAN.

El resultado fue que las 6 ventanas simuladas quedaron marcadas como ruido (`-1`). Esto indica que el algoritmo identificó que estos datos estaban alejados del grupo principal.



# Semana 12 - Autoencoders para detección de anomalías (U3)

### Bloque 1: aprender a copiar para detectar lo raro

**1. ¿Por qué obligar a la red a pasar por un cuello de botella hace que funcione?**

Porque la red tiene que reducir la información y quedarse solamente con los datos más importantes. Después intenta reconstruir los datos originales. De esta manera aprende las características que tienen normalmente las piezas.

**2. ¿Por qué el autoencoder se entrena solo con piezas normales? ¿Qué pasaría si también agregáramos las anómalas?**

Porque queremos que aprenda cómo son las piezas que consideramos normales. Cuando recibe datos diferentes, puede tener dificultades para reconstruirlos y así detectarlos como posibles anomalías. Si también entrenáramos con piezas anómalas, podría aprender que esos datos también son normales.

**3. Da un ejemplo concreto de una anomalía que tu clasificador de la semana 7 no podría manejar.**

Un ejemplo sería que el sensor ultrasónico detectara una distancia que nunca apareció durante el entrenamiento. El clasificador podría confundirla con alguna de las tres clases que conoce: `tapado`, `mal_tapado` o `no_tapado`. En cambio, el autoencoder puede detectar que esos datos son diferentes a los que aprendió.

---

### Bloque 2: autoencoder.py y el umbral

**1. ¿Cuál fue el umbral obtenido y por qué se eligió ese percentil?**

El umbral obtenido fue **7.3518**, utilizando el percentil 95. Se eligió porque permite detectar datos que tienen un error de reconstrucción alto, pero también acepta algunas falsas alarmas. Es una forma de encontrar un punto de separación entre los datos normales y los que pueden ser anomalías.

**2. ¿Cuántas anomalías detectó el autoencoder, comparado con DBSCAN?**

El autoencoder detectó **6 de las 6 anomalías simuladas** que se probaron. En el caso de DBSCAN, anteriormente se obtuvieron 9 datos marcados como ruido en el conjunto original. Sin embargo, no se evaluaron exactamente las mismas muestras, por lo que los resultados no son una comparación directa.

**3. ¿Cuántas falsas alarmas produjo sobre las piezas normales?**

Se obtuvieron **2 falsas alarmas de 27 piezas normales** evaluadas. Esto significa que dos piezas normales superaron el umbral y fueron marcadas como posibles anomalías.

**Resultados de la ejecución:**

- Ventanas normales: 90.
- Características utilizadas: 13.
- Umbral: 7.3518.
- Anomalías detectadas: 6 de 6.
- Falsas alarmas: 2 de 27.
- Modelo guardado como `detector.pkl`.
- Gráfica guardada como `figuras/anomalias.png`.

**Conclusión:**

Con esta práctica aprendí que un autoencoder puede reconocer datos diferentes a los que conoce, revisando qué tan bien logra reconstruirlos. En mis resultados detectó las seis anomalías simuladas, aunque también tuvo dos falsas alarmas. Esto me permitió conocer otra forma de identificar piezas fuera de lo normal.


# Semana 13 - La anomalía como señal de control (U3)

### Antes de la clase

### Bloque 1: Qué hace un sistema cuando no sabe

**Diagrama de decisión**

El sistema comienza recibiendo los datos de una pieza. Primero revisa si es una anomalía y, si no encuentra algo fuera de lo normal, pasa al clasificador para identificar el tipo de pieza.

```text
             Llega una pieza
                    |
                    v
          Detector de anomalías
                    |
              ¿Es anómala?
               /       \
             Sí         No
             |           |
             v           v
          RECHAZO    Clasificador
                         |
                         v
                  Revisar confianza
                         |
                  ¿Menor a 0.6?
                    /       \
                  Sí         No
                  |           |
                  v           v
               RECHAZO   Revisar clase
                            |
                 +----------+----------+
                 |          |          |
                 v          v          v
               Tapado   Mal tapado  No tapado
```

**¿Qué hace mi sistema cuando encuentra una anomalía y por qué elegí esa acción?**

Cuando el detector encuentra una anomalía, el sistema debe rechazar la pieza para evitar que continúe como si fuera una pieza normal. Elegí esta acción porque es mejor detener o separar una pieza que no se reconoce, en lugar de arriesgarse a clasificarla incorrectamente. También permite revisar esos casos después.

**¿Por qué el detector de anomalías va antes que el clasificador?**

Porque primero necesitamos saber si los datos de la pieza son normales o si tienen algo diferente. El clasificador solamente conoce tres tipos de piezas: tapado, mal tapado y no tapado. Si recibe algo que no conoce, podría asignarle una clase equivocada. Por eso primero se utiliza el detector y después el clasificador.

**Ejemplo de una pieza que pasaría el detector de anomalías, pero debería rechazarse por baja confianza.**

Una pieza puede tener datos normales y pasar el detector de anomalías, pero sus características pueden parecerse a dos clases diferentes.

Por ejemplo, el clasificador podría dar estos resultados:

- Tapado: 45 %
- Mal tapado: 40 %
- No tapado: 15 %

En este caso, la confianza más alta es de 45 %, que está por debajo del límite de 60 %. Por lo tanto, el sistema debe rechazar la pieza porque no tiene suficiente seguridad para decidir a qué clase pertenece.

### Bloque 2: Integración del detector en el sistema de control

En este bloque se integrará el detector de anomalías con el programa de control, para que el sistema no solamente muestre resultados en pantalla, sino que también pueda tomar decisiones dependiendo de los datos recibidos.

El objetivo es que primero se revisen las anomalías y después se clasifiquen las piezas normales. Cuando se encuentre una anomalía o una clasificación con poca confianza, el sistema deberá rechazarla.

### Bloque extra: Registro de anomalías

Se agregará un registro para guardar los datos de las anomalías encontradas durante las pruebas. Esto permitirá revisar los resultados posteriormente y conocer cuándo el sistema recibió información diferente a la que utilizó durante su entrenamiento.

El archivo de registro será `datos/registro.csv`.

### Conclusión

En esta semana aprendí que un sistema no siempre debe intentar dar una respuesta, especialmente cuando recibe datos que no conoce. Es importante que pueda reconocer cuándo algo está fuera de lo normal y rechazarlo para evitar errores. Con esto, el proyecto se acerca más a un sistema de inspección que puede tomar decisiones y no solamente mostrar resultados.

### Bloque 2: control.py con anomalías

En este bloque actualicé el archivo `control.py` para integrar el detector de anomalías que había entrenado en la Semana 12 junto con el clasificador que ya tenía de semanas anteriores.

Primero agregué la carga de los dos modelos (`modelo.pkl` y `detector.pkl`), cada uno utilizando su propio escalador y sus respectivas columnas.

Después modifiqué el bucle principal para que siga este orden:

1. Capturar 200 muestras del sensor HC-SR04.
2. Limpiar los datos recibidos.
3. Calcular las 13 características de la ventana.
4. Revisar si la pieza es una anomalía utilizando el autoencoder.
5. Si se detecta una anomalía, enviar la orden de rechazo `R` y no continuar con la clasificación.
6. Si la pieza es normal, utilizar el clasificador para identificarla.
7. Revisar que la confianza sea de al menos 60 %. Si es menor, enviar la orden de rechazo.
8. Si la confianza es suficiente, enviar la orden correspondiente a la clase detectada.

También agregué mensajes para identificar cuándo una pieza es anómala, cuándo tiene poca confianza y cuándo se clasifica normalmente.

#### Tabla de acciones del sistema

| Tipo de pieza | Orden | Respuesta de Arduino |
|---|---|---|
| Tapado | A | Muestra CLASIFICACION: TAPADO |
| Mal tapado | B | Muestra CLASIFICACION: MAL_TAPADO |
| No tapado | C | Muestra CLASIFICACION: NO_TAPADO |
| Rechazo | R | Muestra RECHAZO: ANOMALIA O BAJA CONFIANZA |
| Reposo | 0 | Muestra SISTEMA EN REPOSO |

#### Actualización de control.ino

Se agregó el caso `R` al switch de Arduino para reconocer las piezas rechazadas. De esta manera, Arduino puede distinguir entre las tres clases normales y una pieza que debe rechazarse.

#### Resultado del bloque

Con esta modificación, el sistema ya cuenta con dos revisiones antes de tomar una decisión: primero comprueba si la pieza es anómala y después revisa la confianza del clasificador. Así se evita que el sistema asigne una clase a piezas que no reconoce o que no puede identificar con suficiente seguridad.











### corección de revisión
Estoy empezando a trabajar los errores que tenia dentro de mi revison.md y ademas completé la semana 5 y 6.

### Avance del proyecto
Por el momento corregí lo que tenia mal

### Correcciones y observaciones de revisión – 18/11/2026

Se revisaron los resultados del entrenamiento del clasificador y se corrigió la cantidad de datos utilizados para entrenamiento y prueba, ya que originalmente había una diferencia entre lo escrito y lo que realmente ejecutaba el código.

También quedó pendiente revisar algunas ventanas de la clase `tapado` que el modelo clasificó incorrectamente, comparándolas con una ventana que sí reconoció correctamente. Esto permitirá observar las diferencias entre las señales y entender mejor por qué el modelo tuvo dificultades para clasificarlas.

