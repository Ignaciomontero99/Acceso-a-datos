# Escribir un programa, llamado cut.py, que dado un archivo de texto, un
# delimitador, y una lista de campos, imprima solamente esos campos, separados por ese
# delimitador.

import csv

def main():
    delimitador = ";"
    campos = [0 ,2]

    with open("listado-codigos-postales.csv", "r") as f:
        for linea in f:
            fila = linea.strip().split(delimitador)
            print(fila[campos[0]] + delimitador + fila[campos[1]])

if __name__ == "__main__":
    main()

