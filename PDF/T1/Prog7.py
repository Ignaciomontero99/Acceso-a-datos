# Escriba un programa que permita crear una lista de palabras. Para ello, el programa tiene que pedir un número y luego solicitar ese número de palabras para crear la lista.
# Por último, el programa tiene que escribir la lista.

def update_list(list, element, number):
    if len(list) < number:
        list.append(element)
        print(f"Elemento {element} agregado.")
    else:
        print("No se puede agregar, lista llena.")


def main():
    number = int(input("Escribe el número total de palabras: "))
    list = []

    for i in range (1, number + 1):
        word = input("Escribe una palabra: ")
        update_list(list, word, i)

    print (list)


if __name__ == "__main__":
    main()