# Escriba un programa que pida primero un número par (positivo o negativo) y si el valor no es correcto, muestre un aviso.
# Si el valor es correcto, pedirá un número impar (positivo o negativo) y si el valor no es correcto, mostrará un aviso

def main():
    num_par = int(input("Introduce un número par (positivo o negativo): "))

    if num_par % 2 != 0:
        print("Error: Debes introducir un número par.")
    else:
        print("Has introducido un número par correctamente.")
        num_impar = int(input("Introduce un número impar (positivo o negativo): "))
        if num_impar % 2 == 0:
            print("Error: Debes introducir un número impar.")
        else:
            print("Has introducido un número impar correctamente.")


if __name__ == "__main__":
    main()