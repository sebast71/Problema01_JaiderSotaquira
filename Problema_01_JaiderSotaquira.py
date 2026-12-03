# Actividad: Fase 5 - Evaluación Final POA (Problema 1)
# Estudiante: Jaider Sebastián Sotaquira Ojeda


# BLOQUE 1: DEFINICIÓN DE CONSTANTES
# Guardamos los valores límite en constantes en mayúsculas para no escribir
DURACION_MINIMA_ALTA = 180   # Más de 180 segundos para compromiso Alto
CLICS_MINIMOS_ALTA = 8       # Más de 8 clics para compromiso Alto
DURACION_MAXIMA_BAJA = 60    # Menos de 60 segundos para compromiso Bajo
CLICS_MINIMOS_BAJA = 3       # Menos de 3 clics para compromiso Bajo



# BLOQUE 2: ESTRUCTURA DE DATOS INICIAL (MATRIZ DE SESIONES)
# Creamos una matriz (lista de listas) con 6 sesiones de clientes
# Cada fila sigue el formato exacto:
# [ID del Cliente (str), Duración en segundos (int), Número de clics (int)]
SESIONES_CLIENTES = [
    ["CLI-101", 240, 12],   # Cumple duración > 180 y clics > 8 -> Alto
    ["CLI-102", 45, 6],     # Cumple duración < 60 -> Bajo
    ["CLI-103", 120, 2],    # Cumple clics < 3 -> Bajo
    ["CLI-104", 150, 5],    # No cumple Alto ni Bajo -> Medio
    ["CLI-105", 180, 9],    # Límite exacto: 180 no es > 180, ni < 60 -> Medio
    ["CLI-106", 310, 4],    # Duración alta pero clics en 4 -> Medio
]

# BLOQUE 3: FUNCIÓN DE VALIDACIÓN DE REGISTROS
# Antes de calcular nada, esta función revisa que cada fila de la matriz tenga
# los 3 datos esperados y que sean del tipo y rango correctos.
def validar_sesion(sesion: list) -> tuple[str, int, int]:
    """Valida una fila de la matriz y devuelve sus tres campos limpios.

    Args:
        sesion: Lista con [id_cliente, duracion, clics].

    Returns:
        Tupla con (id_cliente, duracion, clics) ya verificados.

    Raises:
        ValueError: Si la fila no tiene 3 elementos, el ID está vacío o hay negativos.
        TypeError: Si duración o clics no son números enteros válidos.
    """
    # Verificamos que la fila sea una lista y tenga exactamente 3 posiciones
    if not isinstance(sesion, list) or len(sesion) != 3:
        raise ValueError("Cada fila de sesión debe contener exactamente 3 elementos.")

    # Desempaquetamos los 3 valores de la fila en variables locales
    id_cliente, duracion, clics = sesion

    # Validamos que el ID del cliente sea texto (str) y no esté vacío
    if not isinstance(id_cliente, str) or not id_cliente.strip():
        raise ValueError("El ID del cliente debe ser una cadena de texto no vacía.")

    # En Python, bool (True/False) es un subtipo de int; por eso los bloqueamos
    # primero para evitar que pasen como si fueran números enteros.
    if isinstance(duracion, bool) or not isinstance(duracion, int):
        raise TypeError("La duración de la sesión debe ser un número entero.")
    if isinstance(clics, bool) or not isinstance(clics, int):
        raise TypeError("El número de clics debe ser un número entero.")

    # Comprobamos que no existan tiempos ni clics negativos
    if duracion < 0 or clics < 0:
        raise ValueError("La duración y los clics no pueden ser valores negativos.")

    return id_cliente.strip(), duracion, clics


# BLOQUE 4: FUNCIÓN PRINCIPAL DE LÓGICA DE NEGOCIO
# Recibe la duración y los clics por valor (enteros) y aplica las reglas de
# negocio con operadores relacionales (>, <) y lógicos (and, or).
def clasificar_compromiso(duracion: int, clics: int) -> str:
    """Determina el nivel de compromiso ('Alto', 'Bajo' o 'Medio') de una sesión.

    Args:
        duracion: Duración de la sesión en segundos (entero >= 0).
        clics: Cantidad de clics realizados en la sesión (entero >= 0).

    Returns:
        Cadena con la clasificación final: 'Alto', 'Bajo' o 'Medio'.
    """
    # Validación defensiva por si la función se llama de forma independiente
    if isinstance(duracion, bool) or not isinstance(duracion, int):
        raise TypeError("La duración debe ser un número entero.")
    if isinstance(clics, bool) or not isinstance(clics, int):
        raise TypeError("Los clics deben ser un número entero.")
    if duracion < 0 or clics < 0:
        raise ValueError("La duración y los clics no pueden ser negativos.")

    # Regla 1: Compromiso Alto (ambas condiciones deben cumplirse -> operador 'and')
    if duracion > DURACION_MINIMA_ALTA and clics > CLICS_MINIMOS_ALTA:
        return "Alto"
    # Regla 2: Compromiso Bajo (basta con que una se cumpla -> operador 'or')
    elif duracion < DURACION_MAXIMA_BAJA or clics < CLICS_MINIMOS_BAJA:
        return "Bajo"
    # Regla 3: Compromiso Medio (cualquier otro caso intermedio o en el límite)
    else:
        return "Medio"


# BLOQUE 5: PROCEDIMIENTO DE RECORRIDO Y SALIDA DE RESULTADOS
# Recibe la matriz completa por referencia, la recorre fila por fila con un
# ciclo 'for' y muestra en consola el informe final requerido.
def generar_informe_compromiso(sesiones: list[list]) -> None:
    """Recorre la matriz de sesiones e imprime el ID y nivel de compromiso."""
    print("============================================================")
    print("       INFORME DE NIVEL DE COMPROMISO DE SESIONES           ")
    print("============================================================")

    # Recorremos cada fila (lista) almacenada dentro de la matriz
    for sesion in sesiones:
        try:
            # Paso 1 (Entrada/Validación): verificamos los datos de la fila
            id_cliente, duracion, clics = validar_sesion(sesion)

            # Paso 2 (Proceso): calculamos la clasificación de compromiso
            nivel_compromiso = clasificar_compromiso(duracion, clics)

            # Paso 3 (Salida): mostramos el ID del cliente y su clasificación
            print(f"Cliente: {id_cliente:<10} | Clasificación de compromiso: {nivel_compromiso}")
        except (TypeError, ValueError) as error:
            # Si una fila tiene datos corruptos, informamos el error y continuamos
            # con las siguientes filas sin que el programa se detenga.
            print(f"Error en el registro {sesion}: {error}")

    print("============================================================")

# BLOQUE 6: FUNCIÓN PRINCIPAL (PUNTO DE ENTRADA DEL PROGRAMA)
# Organiza la ejecución general llamando al procedimiento del informe.
def main() -> None:
    """Punto de entrada principal de la aplicación."""
    generar_informe_compromiso(SESIONES_CLIENTES)


# Esta condición asegura que main() solo se ejecute cuando corremos este archivo
# directamente y no si se importa desde otro módulo.
if __name__ == "__main__":
    main()