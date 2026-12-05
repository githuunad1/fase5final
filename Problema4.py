# Fundamentos de Programación - Fase 5 - Problema 4


# Datos ficticios del catálogo: título, año, calificación y género.
catalogo = [
    ["Horizonte azul", 2023, 9.0, "Aventura"],
    ["Ruta del silencio", 2020, 8.0, "Drama"],
    ["El último puente", 2019, 9.2, "Acción"],
    ["Ciudad de papel", 2024, 7.5, "Comedia"],
    ["Bajo las estrellas", 2022, 8.5, "Romance"],
    ["Ecos del pasado", 2018, 6.9, "Drama"],
    ["Mundo distante", 2025, 8.0, "Ciencia ficción"]
]

# Criterios definidos para el ejercicio.
CALIFICACION_MINIMA = 8.0
ANIO_LIMITE = 2020


def contar_titulos(matriz, calificacion_minima, anio_limite):
    """Cuenta los títulos que cumplen ambos criterios."""
    contador = 0
    for titulo in matriz:
        anio = titulo[1]
        calificacion = titulo[2]
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1
    return contador


def main():
    """Muestra los criterios y el total de títulos seleccionados."""
    total = contar_titulos(catalogo, CALIFICACION_MINIMA, ANIO_LIMITE)
    print("ANÁLISIS DE LA VIDEOTECA DIGITAL")
    print(f"Calificación mínima: {CALIFICACION_MINIMA}")
    print(f"Año límite: {ANIO_LIMITE}")
    print(f"Total de títulos que cumplen ambos criterios: {total}")


if __name__ == "__main__":
    main()
