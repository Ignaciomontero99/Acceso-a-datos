# Escribir un programa, llamado wc.py que reciba un archivo, lo procese e
# imprima por pantalla cuántas líneas, cuantas palabras y cuántos caracteres contiene el
# archivo

def main():
    line = 0
    words = 0
    character = 0

    with open("fundacion.txt", "r") as f:
        for linea in f:
            line += 1

            count = linea.split()
            words = words +len(count)
            character = character + len(linea)

        print("Lineas contadas: " + str(line))
        print("Palabras contadas: " + str(words))
        print("Caracteres contados: " + str(character))


if __name__ == "__main__":
    main()