# Escribir un programa que le diga al usuario que ingrese una cadena.
# El programa tiene que evaluar la cadena y decir cuantas letras mayúsculas tiene

def contar_mayusculas(text_list):
    contador_mayusculas = 0

    for caracter in text_list:
        if caracter.isupper():
            contador_mayusculas += 1

    return contador_mayusculas

def main():
    text = input("Ingrese una frase: ")

    print("La cantidad de letras mayúsculas en la cadena es:", contar_mayusculas(text))

if __name__ == "__main__":
    main()