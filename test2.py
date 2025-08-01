def resNum(n):
    try:
        return list(map(int, input(n).split()))
    except ValueError:
        print("Masukan angka yang valid!")
        return resNum(n)




val = resNum("Masukan angka : ")

res = sum(val)
print(res)
