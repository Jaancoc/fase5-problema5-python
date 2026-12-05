# Problema 5: registro semanal de horas por recurso
# Datos de ejemplo para practicar la suma y la clasificación.

def calcular_total_y_clasificacion(recurso):
    """Suma las horas de lunes a viernes y devuelve el total y su clasificación."""
    total_horas = 0

    # La posición 0 guarda el nombre; desde la posición 1 están las horas.
    for horas in recurso[1:]:
        total_horas += horas

    if total_horas > 40:
        jornada = "Sobretiempo"
    else:
        jornada = "Horario estándar"

    return total_horas, jornada


def main():
    # Cada fila contiene: nombre, lunes, martes, miércoles, jueves y viernes.
    matriz = [
        ["Recurso 1", 8, 8, 8, 8, 8],
        ["Recurso 2", 9, 8, 9, 8, 9],
        ["Recurso 3", 7, 7, 7, 7, 7],
        ["Recurso 4", 8, 8, 8, 8, 9]
    ]

    print("REGISTRO SEMANAL DE HORAS")
    print("-" * 54)

    # Se procesa e informa cada fila de la matriz.
    for recurso in matriz:
        total, jornada = calcular_total_y_clasificacion(recurso)
        print(f"{recurso[0]}: {total} horas - {jornada}")


if __name__ == "__main__":
    main()
