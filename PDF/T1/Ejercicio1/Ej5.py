# Construir un pequeño programa que convierta números binarios en enteros.

def convert_binary(binary):
    converted_binary = bin(binary)

    return converted_binary


def main():
    binary =  int(input("Dime un número binario: "))

    print("El número convertido es: ", convert_binary(binary))

if __name__ == '__main__':
    main()