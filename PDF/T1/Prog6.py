# Escriba un programa que pida un número entero mayor que cero y que escriba sus divisores.

def main():
    num = int(input("Ingresa un numero: "))

    for i in range(1, num ,+1):
        if num % i == 0:
            print(i)

if __name__ == "__main__":
    main()