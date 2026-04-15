while True:
    caracter = input("\nIngrese un carácter (s, c, v, d u otro): ").lower()

    if caracter == 's':
        print("Soltero(a)")
    elif caracter == 'c':
        print("Casado(a)")
    elif caracter == 'v':
        print("Viudo(a)")
    elif caracter == 'd':
        print("Divorciado(a)")
    else:
        print("Sin especificar")

    opcion = input("¿Desea continuar? (s/n): ").lower()
    if opcion != 's':
        break

print("Programa finalizado.")