# Escribir una función filtrar_palabras() que tome una lista de palabras y un entero n, y devuelva las palabras que tengan más de n caracteres.

def filtrar_palabras(text, num):
    list_palabras = text.split()
    word_list_increment = []

    for palabra in list_palabras:
        if len(palabra) > num:
            word_list_increment.append(palabra)

    return word_list_increment

def main():
    text = "Hola me llamo Ignacio y estoy estudiando desarrollo de aplicaciones multiplataforma"
    num = int(input("Introduce una longitud de palabra:"))

    print(filtrar_palabras(text, num))

if __name__ == "__main__":
    main()