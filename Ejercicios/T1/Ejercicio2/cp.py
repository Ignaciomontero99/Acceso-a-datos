# Escribir un programa, llamado cp.py, que copie todo el contenido de un archivo
# a otro, de modo que quede exactamente igual.

def cp(file):
    fichero = open("fundacion.txt", 'r')
    with open(file, "w") as f:
        for line in fichero:
            f.write(line)

def main():
    file = input("Ingrese el nombre del fichero: ")

    cp(file)

if __name__ == '__main__':
    main()
