# Definir una lista con un conjunto de nombres, imprimir la cantidad de comienzan con la letra a.
# También se puede hacer elegir al usuario la letra a buscar. (Un poco mas emocionante)

def search_initial(initial, list):
    size = len(list)

    word_list = []

    for i in range(size):
        if list[i].startswith(initial):
            word_list.append(list[i])


    return word_list

def main():
    initial = input("Introduce la inicial con la que quieres que comienze la palabra: ")

    list_words = [
        "perro",
        "gato",
        "casa",
        "árbol",
        "coche",
        "libro",
        "ciudad",
        "sol",
        "luna",
        "estrella",
        "mar",
        "montaña",
        "río",
        "flor",
        "fuego",
        "tierra",
        "aire",
        "escuela",
        "amigo",
        "juego"
    ]

    print("El listado de palabras que comiencen con la letra " + initial + " son las siguientes: " + str(search_initial(initial, list_words)))

if __name__ == "__main__":
    main()