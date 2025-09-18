# Escribir una función max_in_list() que tome una lista de números y devuelva el más grande.

def max_in_list(list):
    max_value = list[0]
    for num in list:
        if num > max_value:
            max_value = num
    return max_value

def main():
    list = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
    print(max_in_list(list))

if __name__ == "__main__":
    main()
