# ==========================================================
# ACTIVIDAD FORMATIVA 3
# Implementación y evaluación de filtros digitales
#
# Autor: Perla Delgadillo
#
# Librerías necesarias:
# pip install numpy scipy matplotlib
# ==========================================================

# ==========================
# Importar librerías
# ==========================

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import (
    butter,
    cheby1,
    firwin,
    lfilter,
    freqz
)

# ==========================================================
# 1. Definición de la señal de entrada
# ==========================================================

# Frecuencia de muestreo
fs = 1000  # Hz

# Tiempo de simulación (1 segundo)
t = np.linspace(0, 1, fs, endpoint=False)

# Crear una señal compuesta por tres frecuencias
senal = (
    np.sin(2 * np.pi * 10 * t) +
    0.6 * np.sin(2 * np.pi * 50 * t) +
    0.3 * np.sin(2 * np.pi * 200 * t)
)

# Generar ruido blanco
np.random.seed(10)
ruido = 0.5 * np.random.randn(len(t))

# Señal con ruido
senal_ruidosa = senal + ruido

# ==========================================================
# 2. Graficar la señal original
# ==========================================================

plt.figure(figsize=(12,4))
plt.plot(t, senal_ruidosa)
plt.title("Señal original con ruido")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid(True)
plt.show()

# ==========================================================
# 3. Diseño de filtros
# ==========================================================

# ----------------------------------------------------------
# Filtro Butterworth Pasa Bajos
# ----------------------------------------------------------

orden = 4
fc_baja = 30

b_low, a_low = butter(
    orden,
    fc_baja/(fs/2),
    btype='low'
)

# ----------------------------------------------------------
# Filtro Butterworth Pasa Altos
# ----------------------------------------------------------

fc_alta = 100

b_high, a_high = butter(
    orden,
    fc_alta/(fs/2),
    btype='high'
)

# ----------------------------------------------------------
# Filtro Butterworth Pasa Bandas
# ----------------------------------------------------------

fc1 = 40
fc2 = 80

b_band, a_band = butter(
    orden,
    [fc1/(fs/2), fc2/(fs/2)],
    btype='bandpass'
)

# ----------------------------------------------------------
# Filtro Chebyshev Tipo I
# ----------------------------------------------------------

b_cheby, a_cheby = cheby1(
    4,
    1,
    fc_baja/(fs/2),
    btype='low'
)

# ----------------------------------------------------------
# Filtro FIR con ventana Hamming
# ----------------------------------------------------------

coef_fir = firwin(
    numtaps=51,
    cutoff=30,
    fs=fs,
    window='hamming'
)

# ==========================================================
# 4. Aplicación de filtros
# ==========================================================

senal_low = lfilter(
    b_low,
    a_low,
    senal_ruidosa
)

senal_high = lfilter(
    b_high,
    a_high,
    senal_ruidosa
)

senal_band = lfilter(
    b_band,
    a_band,
    senal_ruidosa
)

senal_cheby = lfilter(
    b_cheby,
    a_cheby,
    senal_ruidosa
)

senal_fir = lfilter(
    coef_fir,
    1,
    senal_ruidosa
)

# ==========================================================
# 5. Comparación de señales
# ==========================================================

plt.figure(figsize=(16,12))

plt.subplot(3,2,1)
plt.plot(t, senal_ruidosa)
plt.title("Señal original")
plt.grid(True)

plt.subplot(3,2,2)
plt.plot(t, senal_low, color='red')
plt.title("Butterworth Pasa Bajos")
plt.grid(True)

plt.subplot(3,2,3)
plt.plot(t, senal_high, color='green')
plt.title("Butterworth Pasa Altos")
plt.grid(True)

plt.subplot(3,2,4)
plt.plot(t, senal_band, color='purple')
plt.title("Butterworth Pasa Bandas")
plt.grid(True)

plt.subplot(3,2,5)
plt.plot(t, senal_cheby, color='orange')
plt.title("Chebyshev Tipo I")
plt.grid(True)

plt.subplot(3,2,6)
plt.plot(t, senal_fir, color='black')
plt.title("Filtro FIR")
plt.grid(True)

plt.tight_layout()
plt.show()

# ==========================================================
# 6. Respuesta en frecuencia de los filtros
# ==========================================================

plt.figure(figsize=(15,10))

# Butterworth pasa bajos
w, h = freqz(b_low, a_low)

plt.subplot(3,2,1)
plt.plot((w/np.pi)*(fs/2), abs(h))
plt.title("Respuesta Butterworth Pasa Bajos")
plt.xlabel("Frecuencia (Hz)")
plt.ylabel("Ganancia")
plt.grid(True)

# Butterworth pasa altos
w, h = freqz(b_high, a_high)

plt.subplot(3,2,2)
plt.plot((w/np.pi)*(fs/2), abs(h))
plt.title("Respuesta Butterworth Pasa Altos")
plt.xlabel("Frecuencia (Hz)")
plt.ylabel("Ganancia")
plt.grid(True)

# Butterworth pasa bandas
w, h = freqz(b_band, a_band)

plt.subplot(3,2,3)
plt.plot((w/np.pi)*(fs/2), abs(h))
plt.title("Respuesta Butterworth Pasa Bandas")
plt.xlabel("Frecuencia (Hz)")
plt.ylabel("Ganancia")
plt.grid(True)

# Chebyshev
w, h = freqz(b_cheby, a_cheby)

plt.subplot(3,2,4)
plt.plot((w/np.pi)*(fs/2), abs(h))
plt.title("Respuesta Chebyshev")
plt.xlabel("Frecuencia (Hz)")
plt.ylabel("Ganancia")
plt.grid(True)

# FIR
w, h = freqz(coef_fir)

plt.subplot(3,2,5)
plt.plot((w/np.pi)*(fs/2), abs(h))
plt.title("Respuesta FIR")
plt.xlabel("Frecuencia (Hz)")
plt.ylabel("Ganancia")
plt.grid(True)

plt.tight_layout()
plt.show()

# ==========================================================
# 7. Comparación entre señal original y pasa bajos
# ==========================================================

plt.figure(figsize=(14,6))

plt.plot(
    t,
    senal_ruidosa,
    label="Original",
    alpha=0.6
)

plt.plot(
    t,
    senal_low,
    label="Butterworth Pasa Bajos",
    linewidth=2
)

plt.legend()
plt.grid(True)
plt.title("Comparación entre la señal original y la señal filtrada")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")

plt.show()

# ==========================================================
# 8. Mensaje final
# ==========================================================

print("="*60)
print("IMPLEMENTACIÓN DE FILTROS DIGITALES COMPLETADA")
print("="*60)

print("\nFiltros implementados:")
print("✔ Butterworth Pasa Bajos")
print("✔ Butterworth Pasa Altos")
print("✔ Butterworth Pasa Bandas")
print("✔ Chebyshev Tipo I")
print("✔ FIR con ventana Hamming")

print("\nSe generaron correctamente:")
print("✔ Señal con ruido")
print("✔ Señales filtradas")
print("✔ Comparación de señales")
print("✔ Respuesta en frecuencia de cada filtro")

print("\nActividad finalizada correctamente.")
print("="*60)