
# PROBLEMA 2 - PROMOCIONES DE UN RESTAURANTE

# Datos iniciales del restaurante

productos = [
    ["Hamburguesa", "Comida rápida", 30000],
    ["Pizza", "Comida rápida", 25000],
    ["Perro caliente", "Comida rápida", 18000],
    ["Ensalada", "Saludable", 22000],
    ["Jugo natural", "Bebidas", 8000],
    ["Lasaña", "Platos fuertes", 28000]
]

# Configuración de la promoción

categoria_objetivo = "Comida rápida"
umbral = 20000
descuento = 0.15

# Funcion para calcular el precio final

def calcular_precio_final(categoria, precio_base):

    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base

    return precio_final

# Mostrar el informe de promociones

print("======================================")
print("       RESTAURANTE - PROMOCIONES")
print("======================================")


# Mostrar el informe de promociones

print("======================================")
print("       RESTAURANTE - PROMOCIONES")
print("======================================")

for producto in productos:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("--------------------------------------")
    print("Producto:", nombre)
    print(f"Precio base: ${precio_base:,.0f}")
    print(f"Precio final: ${precio_final:,.0f}")
    if precio_final < precio_base:
        print("Promocion: 15% de descuento")
    else:
        print("Promocion: No aplica")

print("======================================")
print("       FIN DEL INFORME")
print("======================================")
