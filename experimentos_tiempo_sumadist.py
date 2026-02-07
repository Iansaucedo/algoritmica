
import time
import numpy as np
import matplotlib.pyplot as plt

def sumadist(A):
    n = len(A)
    pila = []
    suma_total = 0
    for i in range(n):
        while pila and A[i] > A[pila[-1]]:
            indice_entrada = pila.pop()
            distancia = i - indice_entrada
            suma_total += distancia
        pila.append(i)
    posicion_final = n
    while pila:
        indice_entrada = pila.pop()
        distancia = posicion_final - indice_entrada
        suma_total += distancia
    return suma_total

def medir_tiempo(func, A, repeticiones=3):
    # Mediana para suavizar ruido
    tiempos = []
    for _ in range(repeticiones):
        t0 = time.perf_counter()
        func(A)
        t1 = time.perf_counter()
        tiempos.append(t1 - t0)
    return float(np.median(tiempos))

# Rango mejor caso: n entre 10^4 y 10^6, paso 10^4
ns_mejor = np.arange(10_000, 1_000_000 + 1, 10_000)
T_mejor = []
for n in ns_mejor:
    A = np.arange(n, 0, -1)  # decreciente
    T_mejor.append(medir_tiempo(sumadist, A))

# Rango peor caso: n entre 10^3 y 10^4, paso 1000
ns_peor = np.arange(1_000, 10_000 + 1, 1_000)
T_peor = []
for n in ns_peor:
    A = np.arange(1, n + 1)  # creciente
    T_peor.append(medir_tiempo(sumadist, A))

with plt.style.context('ggplot'):
    fig, ax = plt.subplots(1, 2, figsize=(12, 4))

    ax[0].plot(ns_mejor, T_mejor, label='Mejor caso')
    ax[0].set_xlabel('$n$')
    ax[0].set_ylabel('$T(n)$ en s')
    ax[0].set_title('SUMADIST: mejor caso')
    ax[0].legend()

    ax[1].plot(ns_peor, T_peor, label='Peor caso', color='tab:red')
    ax[1].set_xlabel('$n$')
    ax[1].set_ylabel('$T(n)$ en s')
    ax[1].set_title('SUMADIST: peor caso')
    ax[1].legend()

plt.show()
