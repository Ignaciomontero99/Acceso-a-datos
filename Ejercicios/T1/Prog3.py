# Escriba un programa que pida primero un número par y luego un número impar (positivos o negativos).
# En caso de que uno o los dos valores no sea correcto, se mostrará un único aviso

def main():
    num_par = int(input("Introduce un número par (positivo o negativo): "))
    num_impar = int(input("Introduce un número impar (positivo o negativo): "))

    if num_par % 2 != 0 or num_impar % 2 == 0:
        print("Error: Debes introducir un número par y un número impar.")
    else:
        print("Has introducido un número par y un número impar correctamente.")


if __name__ == "__main__":
    main()