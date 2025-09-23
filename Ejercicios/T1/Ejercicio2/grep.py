# Escribir un programa, llamado grep.py que reciba una expresión y un archivo e
# imprima las líneas del archivo que contienen la expresión recibida.

def main():
    expression = input("Introduce una palabra que quieras encontrar: ")

    with open("fundacion.txt","r") as file:
        linea = file.readlines()

        for line in linea:
            if expression in line:
                print(line)


if __name__ == "__main__":
    main()
