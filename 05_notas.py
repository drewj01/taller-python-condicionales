# Ejercicio 5: Clasificador de notas académicas

print("=" * 40)
print("CLASIFICADOR DE NOTAS")
print("=" * 40)

# Pedir las 3 notas
n1 = float(input("Ingresa nota 1 (0-100): "))
n2 = float(input("Ingresa nota 2 (0-100): "))
n3 = float(input("Ingresa nota 3 (0-100): "))

# Validar que todas estén en rango
if n1 < 0 or n1 > 100 or n2 < 0 or n2 > 100 or n3 < 0 or n3 > 100:
    print("\n❌ Error: Una o más notas están fuera del rango válido (0-100)")
    print("Programa terminado.")
else:
    # Calcular promedio
    promedio = (n1 + n2 + n3) / 3
    
    # Clasificar según promedio
    if 90 <= promedio <= 100:
        clasificacion = "EXCELENTE"
    elif 80 <= promedio < 90:
        clasificacion = "MUY BUENO"
    elif 70 <= promedio < 80:
        clasificacion = "BUENO"
    elif 60 <= promedio < 70:
        clasificacion = "SUPLETORIO"
    else:
        clasificacion = "REPROBADO"
    
    # Mostrar resultados
    print("\n" + "-" * 30)
    print(f"Nota 1: {n1:.1f}")
    print(f"Nota 2: {n2:.1f}")
    print(f"Nota 3: {n3:.1f}")
    print(f"Promedio: {promedio:.2f}")
    print("-" * 30)
    print(f"CLASIFICACIÓN: {clasificacion}")
    print("-" * 30)