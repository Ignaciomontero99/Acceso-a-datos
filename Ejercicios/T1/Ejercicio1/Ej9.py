# Crear una función contar_vocales(), que reciba una palabra y cuente cuantas letras
# "a" tiene, cuantas letras "e" tiene y así hasta completar todas las vocales.
# Se puede hacer que el usuario sea quien elija la palabra

def contar_vocales(word):
    vocales = {
        "a": 0,
        "e": 0,
        "i": 0,
        "o": 0,
        "u": 0,
    }

    for letra in word.lower():
        if letra in vocales:
            vocales[letra] += 1

    return vocales


def main():
    word = input("Introduce una palabra: ")
    resultado = contar_vocales(word)
    print(resultado)


if __name__ == "__main__":
    main()
