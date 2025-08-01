def isBubleSort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

print(isBubleSort([303, 6, 90, 21, 33, 80, 212]))
print(isBubleSort([101, 1002, 0, 212, 12, 4, 10]))