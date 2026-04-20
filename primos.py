import math


def es_primo(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limite = int(math.isqrt(n)) + 1
    for d in range(3, limite, 2):
        if n % d == 0:
            return False
    return True


def desea_probar_otro_numero() -> bool:
    while True:
        respuesta = input("¿Desea continuar probando con otro número? (s/n): ").strip().lower()
        if respuesta in ("s", "si", "sí", "y", "yes"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("Por favor responda s (sí) o n (no).")


def pedir_numero() -> int:
    while True:
        entrada = input("Ingrese un número: ").strip()
        try:
            return int(entrada)
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero.")


print("Comprobador de números primos\n")

cantidad_comprobaciones = 0
while True:
    numero = pedir_numero()
    cantidad_comprobaciones += 1
    if es_primo(numero):
        print("El número es primo.")
    else:
        print("El número no es primo.")

    if not desea_probar_otro_numero():
        break

print("\n¡Gracias por utilizar el comprobador de números primos!")
print(f"Total de números comprobados: {cantidad_comprobaciones}")
