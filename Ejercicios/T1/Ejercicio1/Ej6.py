# Escribir un pequeño programa donde:
# - Se ingresa el año en curso.
# - Se ingresa el nombre y el año de nacimiento de tres personas.
# - Se calcula cuántos años cumplirán durante el año en curso.
# - Se imprime en pantalla.

def calculate_year(year_birth, year_actual):
    year = year_actual - year_birth

    return year

def main():
    year_actual = int(input("Escribe el año en curso: "))
    person_list = []
    year_birth_list = []

    for i in range(3):
        person = input("Introduce el nombre de la persona " + str(i + 1) + ": ")
        person_list.append(person)
        year_birth = int(input("Introduce el año de nacimiento de " + person + ": "))
        year_birth_list.append(year_birth)

        edad = calculate_year(year_birth, year_actual)
        print("El/la estudiante " + person + " cumplirá " + str(edad) + " años.")

if __name__ == '__main__':
    main()
