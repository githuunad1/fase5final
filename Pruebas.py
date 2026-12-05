from Problema4 import contar_titulos, catalogo

# Cada caso contiene: nombre, matriz, calificación, año y resultado esperado.
casos = [
    ("CP01 - Catálogo original", catalogo, 8.0, 2020, 4),
    ("CP02 - Igual a ambos límites", [["A", 2020, 8.0, "Drama"]], 8.0, 2020, 1),
    ("CP03 - Solo cumple calificación", [["B", 2019, 9.0, "Drama"]], 8.0, 2020, 0),
    ("CP04 - Solo cumple año", [["C", 2024, 7.9, "Drama"]], 8.0, 2020, 0),
    ("CP05 - Ninguno cumple", catalogo, 10.0, 2026, 0),
    ("CP06 - Todos cumplen", catalogo, 1.0, 2018, 7),
    ("CP07 - Matriz vacía", [], 8.0, 2020, 0),
]

aprobadas = 0
for nombre, matriz, calificacion, anio, esperado in casos:
    obtenido = contar_titulos(matriz, calificacion, anio)
    correcto = obtenido == esperado
    if correcto:
        aprobadas += 1
    estado = "CORRECTO" if correcto else "FALLÓ"
    print(f"{nombre}: esperado={esperado}, obtenido={obtenido} - {estado}")

print(f"RESUMEN: {aprobadas}/{len(casos)} pruebas correctas")
if aprobadas != len(casos):
    raise SystemExit(1)
