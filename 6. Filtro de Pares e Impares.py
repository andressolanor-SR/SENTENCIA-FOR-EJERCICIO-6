# Inicializar variables
suma_pares = 0
cantidad_impares = 0

# Leer 10 números
for i in range(10):
    numero = int(input(f"Ingrese el número {i + 1}: "))

    # Verificar si es par o impar
    if numero % 2 == 0:
        suma_pares += numero
    else:
        cantidad_impares += 1

# Mostrar resultados
print("La suma de los números pares es:", suma_pares)
print("La cantidad de números impares ingresados es:", cantidad_impares)