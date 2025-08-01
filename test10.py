def lampu_mati(n):
    if int(n*0.5)*2==n:
        return "lampu menyala"
    else:
        return "lampu mati"
    
inputVal = int(input("Masukan nilai : "))

res = lampu_mati(inputVal)

print(res)
