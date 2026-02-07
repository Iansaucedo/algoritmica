def sumadist(A):
    """
    Calcula la suma de las distancias recorridas por la familia Fu.
    A: Lista de tamaños de los agujeros (basada en índice 0).
    """
    n = len(A)
    pila = []
    suma_total = 0

    # Recorremos los agujeros usando el índice i
    # Usaremos i + 1 para que las distancias coincidan con el enunciado (posiciones 1..n)
    for i in range(n):
        # Mientras haya conejos en la pila y el agujero actual sea mayor
        # que el agujero por el que entró el conejo en la cima de la pila
        while pila and A[i] > A[pila[-1]]:
            indice_entrada = pila.pop()
            # Distancia = posición actual (i+1) - posición entrada (indice_entrada+1)
            distancia = i - indice_entrada
            suma_total += distancia
        
        # El conejo entra por el agujero i
        pila.append(i)

    # Vaciado de la pila: salen por el agujero final (posición n + 1)
    posicion_final = n 
    while pila:
        indice_entrada = pila.pop()
        distancia = posicion_final - indice_entrada
        suma_total += distancia

    return suma_total

# --- Pruebas con los casos anteriores ---
ejemplos = [
    ([1, 2, 3, 4], 4),
    ([5, 4, 3, 2, 1], 15),
    ([3, 1, 8, 1], 6),
    ([2, 9, 6, 3, 9, 4], 12),
    ([1, 3, 6, 9, 2, 2, 6, 1], 14),
    ([6, 2, 8, 7, 5, 9, 9, 4, 8, 3], 22)
]

for i, (datos, esperado) in enumerate(ejemplos, 1):
    resultado = sumadist(datos)
    print(f"Test {i}: {datos} -> Resultado: {resultado} (Esperado: {esperado})")