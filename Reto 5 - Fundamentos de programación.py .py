"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 2: Promoción en el menú de un restaurante
Estudiante: Juan Camilo Torres García
"""

# ------------------------------------------------------------------
# CONSTANTES: reglas de negocio de la promoción
# ------------------------------------------------------------------
CATEGORIA_OBJETIVO = "Platos fuertes"  # categoría que recibe la promoción
UMBRAL_PRECIO = 20000                  # el precio base debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 15              # descuento en porcentaje (15 %)

# ------------------------------------------------------------------
# MATRIZ DEL MENÚ: [Nombre del producto, Categoría, Precio base]
# Precios en pesos colombianos (COP)
# ------------------------------------------------------------------
menu = [
    ["Hamburguesa clásica", "Platos fuertes", 18000],
    ["Pizza personal", "Platos fuertes", 25000],
    ["Pasta carbonara", "Platos fuertes", 22000],
    ["Salchipapa especial", "Comida rápida", 24000],
    ["Limonada de coco", "Bebidas", 9000],
    ["Jugo natural", "Bebidas", 6000],
    ["Brownie con helado", "Postres", 11000],
]


# ------------------------------------------------------------------
# FUNCIÓN: calcula el precio final de un producto
# ------------------------------------------------------------------
def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral):
    """
    Devuelve el precio final de un producto.

    Se aplica el descuento solo si se cumplen LAS DOS condiciones:
      1. La categoría del producto es la categoría objetivo.
      2. El precio base es mayor al umbral establecido.
    Si no se cumplen, se mantiene el precio base.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * PORCENTAJE_DESCUENTO / 100
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return precio_final


# ------------------------------------------------------------------
# PROCEDIMIENTO: da formato de pesos a un valor (ej. 21250 -> $21.250)
# ------------------------------------------------------------------
def formatear_pesos(valor):
    return "$" + f"{valor:,.0f}".replace(",", ".")


# ------------------------------------------------------------------
# PROCEDIMIENTO: recorre la matriz y muestra el informe
# ------------------------------------------------------------------
def mostrar_informe(matriz_menu):
    linea = "=" * 76
    print(linea)
    print("MENÚ DEL RESTAURANTE CON PROMOCIÓN")
    print(f"Promoción: {PORCENTAJE_DESCUENTO}% en '{CATEGORIA_OBJETIVO}' "
          f"con precio base mayor a {formatear_pesos(UMBRAL_PRECIO)}")
    print(linea)
    print(f"{'Producto':<24}{'Categoría':<17}{'Precio base':>12}{'Precio final':>14}{'Promo':>9}")
    print("-" * 76)

    for fila in matriz_menu:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]

        precio_final = calcular_precio_final(precio_base, categoria,
                                             CATEGORIA_OBJETIVO, UMBRAL_PRECIO)

        if precio_final < precio_base:
            promocion = "Sí"
        else:
            promocion = "No"

        print(f"{nombre:<24}{categoria:<17}"
              f"{formatear_pesos(precio_base):>12}"
              f"{formatear_pesos(precio_final):>14}"
              f"{promocion:>9}")

    print(linea)


# ------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ------------------------------------------------------------------
mostrar_informe(menu)
input()