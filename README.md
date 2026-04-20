# 📊 OMV Recharge Forecasting with Prophet

Este repositorio contiene una solución en Python diseñada para predecir las recargas de un Operador Móvil Virtual (OMV).  
Utiliza la librería **Prophet (Meta)** para generar pronósticos basados en series temporales, permitiendo filtrar la información por producto y paquete específico.

---

## 📁 Estructura del Proyecto

El repositorio se compone de los siguientes elementos:

```text
recargas-forecast/
│
├── README.md
├── requirements.txt
├── notebooks/
│   └── demo.ipynb
├── src/
│   └── prophet_model.py
└── images/
    ├── forecast_estatico.png
    └── forecast_dinamico.png
```
  
### Archivos principales

- **`prophet_model.py`**  
  Contiene la lógica central distribuida en dos clases principales:
  - `Periods`: Gestiona el cálculo de horizontes de predicción (días restantes del mes, totales, etc.).
  - `ModelForecast`: Procesa datos, entrena el modelo Prophet y genera visualizaciones.

- **`demo.ipynb`**  
  Notebook con un ejemplo paso a paso del uso del modelo.

- **Imágenes (`images/`)**  
  Ejemplos visuales de los resultados del modelo:
  - `forecast_estatico.png`
  - `forecast_dinamico.png`

---

## 🚀 Funcionamiento

La solución está diseñada de forma modular para integrarse fácilmente en flujos de análisis de datos.

### 1. Gestión de tiempos (`Periods`)

La clase `Periods` automatiza:

- Cálculo del último día del mes
- Días restantes del periodo
- Rango de fechas para predicción

Esto permite construir proyecciones alineadas a cierres de mes.

---

### 2. Modelo de predicción (`ModelForecast`)

Esta clase permite:

- **Filtrado inteligente**  
  Segmenta los datos por producto y paquete antes del modelado.

- **Modelado con Prophet**  
  Captura:
  - Tendencias
  - Estacionalidad semanal
  - Variaciones en el comportamiento de recargas

- **Visualización**  
  Genera gráficas comparando:
  - Datos históricos
  - Predicciones
  - Intervalos de confianza

---

## 📊 Visualizaciones

El modelo contempla dos enfoques principales:

### 📈 Pronóstico Estático
- Basado únicamente en datos históricos
- Muestra tendencia general
- Incluye intervalos de confianza

### 🔄 Pronóstico Dinámico
- Integra datos más recientes
- Ajusta la proyección en tiempo real
- Útil para seguimiento de cierre de mes

---

## 🛠️ Instalación

Asegúrate de tener Python 3.11+ y ejecuta:

```bash
pip install pandas matplotlib prophet
```
o usa el archivo:

```bash
pip install -r requirements.txt
```
---
## 📖 Ejemplo de uso

Puedes ver un flujo completo en:

📓 notebooks/demo.ipynb

---

## 🧠 Skills Demonstrated

Este proyecto demuestra habilidades clave en análisis de datos y modelado de series de tiempo:

- **Time Series Forecasting**  
  Construcción de modelos predictivos para datos temporales utilizando Prophet.

- **Data Cleaning & Transformation**  
  Procesamiento y preparación de datos para modelado (feature selection, agregaciones, limpieza).

- **Analytical Thinking**  
  Diseño de enfoques de pronóstico estático y dinámico para distintos escenarios de negocio.

- **Data Visualization**  
  Creación de visualizaciones claras para interpretar tendencias, predicciones e intervalos de confianza.

- **Modular Programming**  
  Desarrollo de clases reutilizables (`Periods`, `ModelForecast`) para estructurar la lógica del modelo.

- **Business Understanding**  
  Aplicación del modelo a un caso real de telecomunicaciones (recargas OMV) enfocado en proyección de ingresos y comportamiento de usuarios.

---

## 🛠️ Tech Stack

Las principales tecnologías utilizadas en este proyecto son:

- **Python 3.11+**
- **pandas** → Manipulación y transformación de datos
- **matplotlib** → Visualización de datos
- **prophet (Meta)** → Modelado de series de tiempo
- **Jupyter Notebook** → Documentación interactiva y análisis exploratorio

---


## 🔐 Nota sobre los datos

Los datos utilizados en este proyecto han sido anonimizados o simulados para proteger información confidencial.

La lógica del modelo se mantiene fiel a un entorno real de negocio.

---

## ✒️ Autor

Carlos A. Palacio A.
