# Definir una tupla con 10 edades de personas. Imprimir la cantidad de personas con
# edades superiores a 20.
# Puedes variar el ejercicio para que sea el usuario quien ingrese las edades.


def count_age(age):
    size = len(age)
    list_age20 = []

    for i in range(size):
        if age[i] > 20:
            list_age20.append(age[i])


    return list_age20

def main():
    list_age =[]
    size_list = int(input("Introduce cuantas edades vas a introducir: "))
    for i in range(size_list):
        list_age.append(int(input("Introduce edad: ")))

    print("El listado de las edades mayores de 20 es: "+ str(count_age(list_age)))

if __name__ == "__main__":
    main()