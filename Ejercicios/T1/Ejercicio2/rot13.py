# Escribir un programa, llamado rot13.py que reciba un archivo de texto de origen
# y uno de destino, de modo que para cada línea del archivo origen, se guarde una línea
# cifrada en el archivo destino. El algoritmo de cifrado a utilizar será muy sencillo: a cada
# carácter comprendido entre la a y la z, se le suma 13 y luego se aplica el módulo 26, para
# obtener un nuevo carácter.

def encrypt(line):
    result = ""
    for character in line:
        if 'a' <= character <= 'z': # Comprobamos si es letra minúscula
            position = ord(character) - ord('a') # Convertimos la letra en número mediante Código ASCII y restamos el código Ascii de a
            new_position = (position + 13) % 26 # Sumamos 13 al valor y luego %26 para que no pase de 25 (z)
            new_character = chr(new_position + ord('a')) # Convertimos el número de vuelta a una letra
            result += new_character
        else:
            result += character
    return result


def main():
    new_file = open("encrypted_fundación.txt", "w")

    with open ("fundacion.txt", "r") as f:
        file_lines = f.readlines()
        for line in file_lines:
            new_file.write(encrypt(line))

if __name__ == "__main__":
    main()
