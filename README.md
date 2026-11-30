# Análisis del Funnel de Conversión Web con Python

## Objetivo del proyecto

El objetivo de este proyecto es analizar el comportamiento de los usuarios dentro de un proceso de compra online (*Conversion Funnel*), identificar en qué etapas se pierden usuarios y detectar el punto con mayor caída de conversión.

El análisis permite responder a tres preguntas:

- ¿Cuántos usuarios llegan a cada etapa del proceso de compra?
- ¿Qué porcentaje de usuarios avanza de una etapa a la siguiente?
- ¿En qué transición se produce la mayor fuga de usuarios?

## 1. Datos iniciales

Se parte de una lista de diccionarios (`eventos_web`) que contiene información sobre las interacciones de los usuarios con una web.

Cada registro incluye tres campos:

| Campo | Descripción |
|---|---|
| `user id` | Identificador único del usuario |
| `etapa` | Fase del proceso de compra |
| `dispositivo` | Dispositivo desde el que accede el usuario |

Las cuatro etapas del funnel son:

1. **Visita:** el usuario accede a la web.
2. **Registro:** el usuario completa el registro.
3. **Carrito:** el usuario añade un producto al carrito.
4. **Compra:** el usuario finaliza la compra.

Los datos iniciales contienen registros duplicados y diferencias en el formato de las etiquetas, por lo que es necesario realizar una limpieza antes del análisis.

## 2. Limpieza y normalización de datos

**Función: `limpiar_eventos_web(eventos_web)`**

Esta función prepara los datos para garantizar que el análisis sea consistente.

Realiza dos operaciones:

- **Normalización:** utiliza `.strip().lower()` para eliminar espacios innecesarios y convertir todas las etiquetas de las etapas a minúsculas.
- **Eliminación de duplicados:** utiliza un conjunto (`set`) para identificar combinaciones repetidas de usuario y etapa.

La clave de identificación de cada evento se construye mediante una tupla:

```python
clave = (evento["user id"], evento["etapa"])
```

De esta forma, un mismo usuario solo se contabiliza una vez por cada etapa, aunque aparezca repetido en los datos originales.

La función devuelve una nueva lista llamada `eventos_limpios`, que contiene los registros depurados.

## 3. Recuento de usuarios por etapa

**Función: `contar_etapas(eventos_limpios)`**

Una vez limpios los datos, esta función calcula cuántos usuarios únicos han alcanzado cada fase del proceso de compra.

Se inicializa un diccionario con las cuatro etapas y un contador a cero:

```python
conteo_etapas = {
    "visita": 0,
    "registro": 0,
    "carrito": 0,
    "compra": 0
}
```

Mediante un bucle `for`, se recorre la lista de eventos y se incrementa el contador correspondiente a cada etapa.

El resultado es un diccionario con el número de usuarios registrados en cada fase del funnel.

## 4. Análisis de conversión y detección de fugas

**Función: `detectar_fugas(conteo_etapas)`**

Esta función analiza el rendimiento del funnel y permite identificar en qué transición se pierde el mayor porcentaje de usuarios.

### 4.1. Cálculo de las tasas de conversión

Se calcula el porcentaje de usuarios que avanza de una etapa a la siguiente.

La fórmula utilizada es:

**Tasa de conversión = (Usuarios de la etapa siguiente / Usuarios de la etapa actual) × 100**

Se calculan tres tasas:

- Visita → Registro
- Registro → Carrito
- Carrito → Compra

Los resultados se redondean a un decimal mediante `round(valor, 1)`.

### 4.2. Cálculo de las caídas de conversión

Para identificar dónde se pierden usuarios, se calcula el porcentaje de caída de cada transición.

**Caída de conversión = 100 - Tasa de conversión**

Esto permite conocer qué porcentaje de usuarios no avanza a la siguiente etapa respecto al total de usuarios de la etapa anterior.

### 4.3. Identificación de la mayor fuga

Se utiliza una lista (`caidas`) para almacenar los tres porcentajes de caída.

Con la función `max()` se obtiene el valor más alto:

```python
mayor_caida = max(caidas)
```

Finalmente, mediante una estructura condicional `if / elif / else`, se identifica la transición en la que se produce la mayor pérdida de usuarios.

La función devuelve las tres tasas de conversión, las tres caídas, el porcentaje de mayor caída y la etapa donde se produce.

## 5. Resultados del análisis

Una vez ejecutadas las funciones, se obtienen los siguientes resultados:

### Usuarios por etapa

| Etapa | Usuarios |
|---|---:|
| Visita | 6 |
| Registro | 4 |
| Carrito | 3 |
| Compra | 2 |

### Tasas de conversión

| Transición | Conversión |
|---|---:|
| Visita → Registro | 66,7 % |
| Registro → Carrito | 75,0 % |
| Carrito → Compra | 66,7 % |

### Caídas de conversión

| Transición | Caída |
|---|---:|
| Visita → Registro | 33,3 % |
| Registro → Carrito | 25,0 % |
| Carrito → Compra | 33,3 % |

### Mayor fuga detectada

La mayor caída de conversión es del **33,3 %**.

Se produce en dos transiciones:

- Visita → Registro.
- Carrito → Compra.

Ambas presentan el mismo porcentaje de caída.

**Nota:** la implementación actual utiliza `if / elif / else` y, en caso de empate, devuelve únicamente la primera transición que encuentra. Por eso identifica Visita → Registro como mayor fuga, aunque también existe una caída igual entre Carrito y Compra.

## 6. Herramientas y conceptos de Python utilizados

Durante el desarrollo del proyecto se han aplicado los siguientes conceptos:

| Concepto | Aplicación |
|---|---|
| Listas | Almacenamiento de los eventos web |
| Diccionarios | Estructuración y recuento de datos |
| Bucles `for` | Recorrido de los registros |
| Condicionales `if / elif / else` | Control de duplicados e identificación de fugas |
| Conjuntos (`set`) | Detección de eventos duplicados |
| Tuplas | Almacenamiento y devolución de múltiples resultados |
| Funciones | Organización del código en tareas independientes |
| `.strip()` y `.lower()` | Limpieza y normalización de texto |
| `round()` | Redondeo de porcentajes |
| `max()` | Identificación del mayor porcentaje de caída |
| F-strings | Presentación de resultados mediante mensajes personalizados |

## 7. Conclusiones

Este proyecto permite realizar un análisis básico de un funnel de conversión mediante Python, partiendo de datos sin depurar hasta obtener indicadores que facilitan la interpretación del comportamiento de los usuarios.

El análisis permite detectar las transiciones con mayor pérdida de usuarios y aporta información útil para identificar posibles oportunidades de optimización del proceso de compra.

**Posibles mejoras futuras:**

- Analizar las tasas de conversión por dispositivo (mobile, desktop y tablet).
- Identificar las diferencias de comportamiento entre segmentos de usuarios.
- Representar visualmente el funnel mediante gráficos.
- Adaptar el análisis para trabajar con bases de datos de mayor volumen.
