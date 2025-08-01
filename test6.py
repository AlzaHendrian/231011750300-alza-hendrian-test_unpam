def sortArr(n):
    try:
        return list(map(int, input(n).split()))
    except ValueError:
        print("Masukan angka yang valid!")
        return sortArr(n)


val = sortArr("Masukan tahun : ")

sortVal = sorted(val)

res = " ".join(str(num) for num in sortVal)

print(res)