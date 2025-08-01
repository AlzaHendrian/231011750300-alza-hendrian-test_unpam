def growUpNumber(n):
    return list(range(n,-1,-1)) if n > 0 else []

inputVal = int(input("Masukan angka : "))

res = growUpNumber(inputVal)

print(res)