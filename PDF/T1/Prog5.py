# Escriba un programa que pida dos números enteros y escriba qué números son pares y cuáles impares desde el primero hasta el segundo.

def main():
     num1 = int(input("Escriba el primer número entero."))
     num2 = int(input("Escriba el segundo número entero."))

     for num in range(num1, num2 + 1):
         if num % 2 == 0:
             print("El número " + str(num) + " es par.")
         else:
             print("El número " + str(num) + " es impar.")

if __name__ == '__main__':
    main()