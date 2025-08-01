def kabisatOfYear(n):
    try:
        return int(input(n))
    except ValueError:
        print("Masukan angka yang valid!")
        return kabisatOfYear(n)


val = kabisatOfYear("Masukan tahun : ")
if (val % 4 == 0 and val % 100 != 0) or val % 400 == 0:
    print("Ya")
else :
    print("Tidak")
