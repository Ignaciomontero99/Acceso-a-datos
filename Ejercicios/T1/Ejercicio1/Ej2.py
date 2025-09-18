# Escribir una función mas_larga() que tome una lista de palabras y devuelva la más larga.

def mas_larga(text):
    list_text = text.split()

    max_text = list_text[0]
    for text in list_text:
        if len(text) > len(max_text):
            max_text = text

    return max_text

def main():
    text = "Hola me llamo Ignacio y estoy estudiando desarrollo de aplicaciones multiplataforma"

    print(mas_larga(text))



if __name__ == "__main__":
    main()