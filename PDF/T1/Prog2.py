#Escriba un programa que pida el peso (en kilogramos) y la altura (en metros) de una persona y que calcule su índice de masa corporal (imc).

def main():
    weight = int(input("Escriba el peso (en kg) del paciente: "))
    height = float(input("Escriba la altura (en m) del paciente: "))

    imc = weight / (height * height)

    print("El IMC es: ", imc)


if __name__ == "__main__":
    main()