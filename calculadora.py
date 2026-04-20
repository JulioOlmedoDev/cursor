print("Hola, bienvenido/a a la calculadora. Es un gusto ayudarte hoy.")

print("\nOperaciones disponibles:")
print("1. Suma")
print("2. Resta")
print("3. Multiplicación")
print("4. División")

# Validar opción hasta que sea correcta
while True:
    opcion_texto = input("\nElige una opción (1-4): ")
    if opcion_texto in ("1", "2", "3", "4"):
        opcion = int(opcion_texto)
        break
    print("Opción inválida. Por favor, ingresa 1, 2, 3 o 4.")


def pedir_numero(mensaje):
    """Solicita un número y reintenta hasta recibir un valor válido."""
    while True:
        entrada = input(mensaje)
        try:
            return float(entrada)
        except ValueError:
            print("Entrada inválida. Debes ingresar un número.")


num1 = pedir_numero("\nIngresa el primer número: ")
num2 = pedir_numero("Ingresa el segundo número: ")

if opcion == 1:
    resultado = num1 + num2
    operacion = "suma"
elif opcion == 2:
    resultado = num1 - num2
    operacion = "resta"
elif opcion == 3:
    resultado = num1 * num2
    operacion = "multiplicación"
else:
    # Si elige división, validamos división entre cero
    while num2 == 0:
        print("No se puede dividir entre cero. Ingresa otro segundo número.")
        num2 = pedir_numero("Ingresa el segundo número: ")
    resultado = num1 / num2
    operacion = "división"

print(f"\nEl resultado de la {operacion} es: {resultado}")
print("¡Gracias por usar la calculadora! Que tengas un excelente día.")