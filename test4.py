def resAllNum(n):
    try:
        return list(map(int, input(n).split()))
    except ValueError:
        print("Masukan angka yang valid!")
        return resAllNum(n)


val = resAllNum("Masukan angka : ")

res = sum(val)
print(res)
