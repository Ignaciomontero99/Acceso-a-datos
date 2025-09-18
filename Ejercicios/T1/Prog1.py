#Escriba un programa que pida dos números y que escriba su media aritmética.
def main():
    num1 = int(input("Escribe el primer número: "))
    num2 = int(input("Escribe el segundo número: "))

    media = (num1 + num2) / 2

    print ("El resultado es: ", media)


if __name__ == "__main__":
    main()