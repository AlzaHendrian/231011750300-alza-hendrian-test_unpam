def oddOrEven(n):
    try:
        return int(input(n))
    except ValueError:
        print("Masukan angka yang valid!")
        return oddOrEven(n)




val = oddOrEven("Masukan angka : ")

if val % 2 == 0:
    print("Genap")
else:
    print("Ganjil")