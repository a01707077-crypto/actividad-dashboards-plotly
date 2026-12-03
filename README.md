# 🦈 Ataques de tiburón en el mundo — DASHboards y Plotly

Actividad de la materia **UF5. Visualización de datos**. Analizamos más de 6,000 incidentes entre tiburones y personas registrados en el Global Shark Attack File con **Plotly Express**, y construimos un **dashboard interactivo con Dash** donde se puede elegir cuál de las 10 gráficas ver.

## 👩‍💻 Integrantes

| Nombre | Matrícula |
|---|---|
| Valentina [Apellidos] | [Matrícula] |
| Arlet [Apellidos] | [Matrícula] |

## 📊 Dataset

**Global Shark Attacks**: https://www.kaggle.com/datasets/teajay/global-shark-attacks

Usamos el archivo `attacks.csv`, con datos del **Global Shark Attack File** del Shark Research Institute. Tiene 6,301 incidentes reales hasta junio de 2018, con país, región, año, hora, actividad de la víctima, sexo, edad, tipo de incidente, especie del tiburón y si el ataque fue fatal.

Lo elegimos porque es un dataset **real y poco común** (no es de tutorial) y porque **México ocupa el 8.° lugar mundial** en ataques, con una de las tasas de muerte más altas. Además, los datos se capturaron a mano, así que fue un buen reto de limpieza.

## 📁 Contenido del repositorio

| Archivo | Descripción |
|---|---|
| `Analisis_Tiburones_Plotly.ipynb` | Notebook con la limpieza, el análisis exploratorio, los esquemas de color y las 10 gráficas, cada una con su interpretación |
| `dashboard_tiburones.py` | Dashboard en Dash: un `Dropdown` para elegir la gráfica, que actualiza la figura, su título y la descripción en `Markdown` |
| `attacks.csv` | Datos descargados de Kaggle |
| `requirements.txt` | Librerías necesarias |

## 🧩 Cómo está construido el dashboard

Siguiendo lo visto en clase, el dashboard se basa en los 3 conceptos de toda app de Dash:

* **Components:** `dcc.Markdown` (título, integrantes y descripción), `dcc.Dropdown` (selección de gráfica) y `dcc.Graph` (la figura).
* **Layout:** `dbc.Container` con `dbc.Row` y `dbc.Col` de **Dash Bootstrap Components** (tema `LUX`).
* **Callback:** una función que recibe la opción del `Dropdown` (**Input**) y regresa la gráfica con su título y la descripción debajo (**Outputs**).

## 🎨 Esquemas de color

Todas las paletas parten de un azul marino (`#1F547A`), y en todo el análisis **el coral significa "fatal"**:

* **Monocromático / secuencial azul:** conteos de ataques.
* **Complementario:** azul marino + coral, para separar fatal de no fatal o resaltar a México.
* **Secuencial coral:** porcentajes de ataques fatales.
* **Triádico:** azul, magenta y verde lima, para 3 países.
* **Análogo:** tonos entre turquesa e índigo, para varias categorías.

## 📈 Las 10 gráficas

| # | Tipo | Pregunta |
|---|---|---|
| 1 | Líneas | ¿Los ataques y las muertes han aumentado con los años? |
| 2 | Mapa coroplético | ¿En qué países hay más ataques? |
| 3 | Barras horizontales | ¿Qué lugar ocupa México? |
| 4 | Dona | ¿Los ataques fueron provocados? |
| 5 | Dispersión con rug | ¿Los países con más ataques son los más peligrosos? |
| 6 | Polar | ¿Hay una temporada de ataques? |
| 7 | Histograma | ¿A qué hora ocurren? |
| 8 | Violín | ¿Qué edad tienen las víctimas? |
| 9 | Sunburst | ¿Qué actividad es más peligrosa? |
| 10 | Mapa de calor | ¿Los ataques son menos mortales que antes? |

## ▶️ Cómo ejecutarlo

```bash
pip install -r requirements.txt
python dashboard_tiburones.py
```

Después abrir en el navegador: http://127.0.0.1:8050

Para el notebook, abrir `Analisis_Tiburones_Plotly.ipynb` en Jupyter, VS Code o Google Colab (en Colab hay que subir primero el archivo CSV).

## 📌 Principales hallazgos

1. Los ataques no fatales llegaron a su récord en 2015, pero la proporción de muertes bajó de 59% (1900s) a 8% (2010s).
2. EE. UU., Australia y Sudáfrica suman el 66% de los ataques.
3. México está en el 8.° lugar mundial y el 54% de sus ataques fueron fatales, contra el 9% en EE. UU.
4. Los ataques siguen al verano y al horario de playa: el 67% ocurre entre las 11:00 y las 17:59.
5. Nadar es más riesgoso que surfear: el 37% de los ataques a nadadores fue fatal, contra el 13% en surf.
