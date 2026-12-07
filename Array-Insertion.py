arr = [10, 20, 30, 40]

index = 2
value = 25

arr.append(0)

for i in range(len(arr) - 1, index, -1):
    arr[i] = arr[i - 1]

arr[index] = value

print(arr)
