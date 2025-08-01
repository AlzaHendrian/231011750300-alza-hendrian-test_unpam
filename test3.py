def maxNum(n):
    try:
        return list(map(int, input(n).split()))
    except ValueError:
        print("Masukan angka yang valid!")
        return maxNum(n)




val = maxNum("Masukan angka : ")

res = max(val)
print(res)
