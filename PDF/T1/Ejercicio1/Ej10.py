# Escriba una función es_bisiesto() que determine si un año determinado es un año bisiesto.
# Un año bisiesto es divisible por 4, pero no por 100. También es divisible por 400

def es_bisiest(year):
    valor = False
    if year % 4 == 0 and (year % 100!= 0 or year % 400 == 0):
        valor = True

    return valor

def main():
    year = int(input("Dime un año que quieras saber si es bisiesto o no: "))


    if es_bisiest(year) == True:
        print("El año " + str(year) + " es bisiesto")
    else:
        print("El año " + str(year) + " no es bisiesto")

if __name__ == '__main__':
    main()