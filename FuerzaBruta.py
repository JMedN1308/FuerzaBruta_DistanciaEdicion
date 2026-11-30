import time

llamadas = 0  # cuenta cuantas veces se llama a la funcion (nuestro "numero de operaciones")


def edicion_fuerza_bruta(cadena1, cadena2, i, j):
    """
    Devuelve la distancia de edicion entre las primeras i letras de cadena1
    y las primeras j letras de cadena2.
    """
    global llamadas
    llamadas += 1

    # Caso base 1: cadena1 se acabo -> hay que insertar las j letras que faltan
    if i == 0:
        return j

    # Caso base 2: cadena2 se acabo -> hay que eliminar las i letras que sobran
    if j == 0:
        return i

    # Si las ultimas letras son iguales, no cuesta nada; si no, cuesta 1
    if cadena1[i - 1] == cadena2[j - 1]:
        costo = 0
    else:
        costo = 1

    # Probamos las 3 operaciones (cada una es una llamada recursiva)
    eliminacion = edicion_fuerza_bruta(cadena1, cadena2, i - 1, j) + 1
    insercion = edicion_fuerza_bruta(cadena1, cadena2, i, j - 1) + 1
    reemplazo = edicion_fuerza_bruta(cadena1, cadena2, i - 1, j - 1) + costo

    # Nos quedamos con la menor
    distancia = eliminacion
    if insercion < distancia:
        distancia = insercion
    if reemplazo < distancia:
        distancia = reemplazo
    return distancia


def medir(cadena1, cadena2):
    """Ejecuta el algoritmo y devuelve (distancia, llamadas, tiempo en segundos)."""
    global llamadas
    llamadas = 0
    inicio = time.perf_counter()
    resultado = edicion_fuerza_bruta(cadena1, cadena2, len(cadena1), len(cadena2))
    fin = time.perf_counter()
    return resultado, llamadas, fin - inicio


if __name__ == "__main__":
    escenarios = [
        ("Escenario 1 (corto)", "kitten", "sitting"),
        ("Escenario 2 (mediano)", "intention", "execution"),
        ("Escenario 3 (largo)", "abcdefghij", "badcfehgji"),
    ]

    print("FUERZA BRUTA - DISTANCIA DE EDICION")
    print("=" * 60)
    for nombre, c1, c2 in escenarios:
        d, n, t = medir(c1, c2)
        print(nombre)
        print(f"  Cadenas   : '{c1}' -> '{c2}'")
        print(f"  Distancia : {d}")
        print(f"  Llamadas  : {n}")
        print(f"  Tiempo    : {t:.4f} s")
        print("-" * 60)