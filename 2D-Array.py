rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

arr = []

for i in range(rows):
    row = []

    for j in range(cols):
        value = int(input("Enter element: "))
        row.append(value)

    arr.append(row)

print("2D Array:")

for row in arr:
    print(row)
