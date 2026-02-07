# SUMADIST

**Entrada:** A (array de $n$ enteros positivos)  
**Salida:** suma_total (entero)

```text
ALGORITMO SUMADIST(A[1..n]):
    pila = CREAR_PILA_VACIA()
    suma_total = 0

    PARA i DESDE 1 HASTA n HACER:
        // Mientras la pila no esté vacía y el agujero actual sea mayor que el anterior
        MIENTRAS NO pila.vacia() Y A[i] > A[pila.cima()] HACER:
            indice_entrada = pila.desapilar()
            distancia = i - indice_entrada
            suma_total = suma_total + distancia
        FIN MIENTRAS

        // El conejo entra por el agujero i y se queda esperando su salida
        pila.apilar(i)
    FIN PARA

    // Los conejos que quedan en la pila salen por el agujero final
    // El agujero final está en la posición n + 1
    MIENTRAS NO pila.vacia() HACER:
        indice_entrada = pila.desapilar()
        distancia = (n + 1) - indice_entrada
        suma_total = suma_total + distancia
    FIN MIENTRAS

    DEVOLVER suma_total
FIN ALGORITMO
```