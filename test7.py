
val = input("Masukan kalimat : ")

sortVal = sorted(val)

res = "".join(str(num) for num in sortVal)

print(res)
