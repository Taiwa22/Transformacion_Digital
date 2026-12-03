def calcular_promedio_estudiante(numeros):
    """
    Calcula el promedio de las notas de un estudiante.

    Parámetros:
        numeros (list): Lista de valores numéricos.

    Retorna:
        float: Promedio de las notas o cero si la lista está vacía.
    """
    return sum(numeros) / len(numeros) if numeros else 0

# Ejemplo de uso
datos = [9.5, 7, 8, 6, 9]

promedio = calcular_promedio_estudiante(datos)

print("El promedio del estudiante es:", promedio)
