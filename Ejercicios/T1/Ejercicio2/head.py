# Escribir un programa, llamado head que reciba un archivo y un número N e
# imprima las primeras N líneas del archivo

def head(num):
    with open("fundacion.txt", "r") as file:
        for i, line in enumerate(file):
            if i >= num:
                return i
            print(line, end="")

def main():
    num = int(input("Ingresa un numero de líneas que quieras mostrar: "))

    head(num)

if __name__ == '__main__':
    main()