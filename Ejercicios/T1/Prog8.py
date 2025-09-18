# Escriba un programa que permita crear una lista de palabras y que, a continuación, pida
# una palabra y diga cuántas veces aparece esa palabra en la lista.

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

    print(list)

    search_word = input("Dime la palabra a buscar: ")
    count = list.count(search_word)
    print("Veces repetidas la palabra"+ search_word + ": " + str(count))


if __name__ == "__main__":
    main()