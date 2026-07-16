# Implementación y Evaluación de Filtros Digitales en Python

## Descripción del proyecto

Este proyecto fue desarrollado como parte de la **Actividad Formativa 3: Implementación y evaluación de filtros digitales**. El objetivo es diseñar, implementar y analizar diferentes filtros digitales utilizando Python para procesar señales con ruido y evaluar su comportamiento mediante gráficas y análisis de la respuesta en frecuencia.

Se implementaron filtros digitales de tipo **FIR** e **IIR**, empleando los métodos **Butterworth**, **Chebyshev Tipo I** y **FIR con ventana Hamming**, utilizando las bibliotecas **NumPy**, **SciPy** y **Matplotlib**.

---

## Objetivos

- Diseñar filtros digitales pasa bajos, pasa altos y pasa bandas.
- Implementar filtros FIR e IIR en Python.
- Analizar señales antes y después del filtrado.
- Visualizar la respuesta en frecuencia de cada filtro.
- Comparar el desempeño de los diferentes filtros digitales.

---

## Tecnologías utilizadas

- Python 3
- NumPy
- SciPy
- Matplotlib
- Git
- GitHub

---

## Librerías necesarias

Antes de ejecutar el proyecto, instala las dependencias con el siguiente comando:

```bash
pip install numpy scipy matplotlib
```

---

## Estructura del proyecto

```
Filtros-Digitales-Python/
│
├── filtros.py
├── README.md
└── imágenes/ (opcional)
```

---

## Funcionamiento del programa

El programa realiza las siguientes tareas:

1. Genera una señal compuesta por varias frecuencias.
2. Agrega ruido blanco para simular una señal contaminada.
3. Diseña filtros digitales utilizando SciPy.
4. Aplica filtros Butterworth, Chebyshev y FIR.
5. Grafica la señal antes y después del filtrado.
6. Muestra la respuesta en frecuencia de cada filtro.
7. Compara los resultados obtenidos.

---

## Filtros implementados

### Filtro Butterworth Pasa Bajos

Permite conservar las frecuencias bajas y eliminar gran parte del ruido de alta frecuencia.

---

### Filtro Butterworth Pasa Altos

Permite conservar únicamente las frecuencias superiores a la frecuencia de corte.

---

### Filtro Butterworth Pasa Bandas

Permite el paso únicamente de un rango específico de frecuencias.

---

### Filtro Chebyshev Tipo I

Filtro IIR con una transición más rápida que Butterworth, presentando pequeñas ondulaciones en la banda de paso.

---

### Filtro FIR con ventana Hamming

Filtro de respuesta finita al impulso diseñado mediante una ventana Hamming, caracterizado por su estabilidad y respuesta lineal en fase.

---

## Resultados obtenidos

Durante la ejecución del programa se generan las siguientes gráficas:

- Señal original con ruido.
- Señal filtrada mediante Butterworth pasa bajos.
- Señal filtrada mediante Butterworth pasa altos.
- Señal filtrada mediante Butterworth pasa bandas.
- Señal filtrada mediante Chebyshev Tipo I.
- Señal filtrada mediante FIR.
- Comparación entre todas las señales.
- Respuesta en frecuencia de cada filtro.

Estas gráficas permiten observar cómo cada filtro modifica la señal y elimina determinadas componentes de frecuencia.

---

## Ejecución del programa

Ejecutar desde la terminal:

```bash
python filtros.py
```

---

## Aplicaciones de los filtros digitales

Los filtros digitales tienen múltiples aplicaciones en diferentes áreas de la ingeniería y la tecnología, entre ellas:

- Procesamiento digital de señales.
- Telecomunicaciones.
- Audio digital.
- Procesamiento de imágenes.
- Sistemas biomédicos.
- Automatización industrial.
- Instrumentación electrónica.
- Redes de comunicación.
- Inteligencia Artificial aplicada al procesamiento de señales.

---

## Conclusiones

La implementación de filtros digitales permitió comprobar la importancia del procesamiento digital de señales para eliminar ruido y aislar componentes de frecuencia específicas. Los filtros Butterworth ofrecieron una respuesta suave, el filtro Chebyshev presentó una transición más pronunciada y el filtro FIR destacó por su estabilidad y respuesta lineal en fase.

El uso de Python junto con las bibliotecas NumPy, SciPy y Matplotlib facilitó el diseño, implementación y visualización de los resultados, permitiendo analizar de manera eficiente el comportamiento de cada filtro.

---

## Autor

**Perla Delgadillo**

Actividad Formativa 3

Implementación y Evaluación de Filtros Digitales

---
