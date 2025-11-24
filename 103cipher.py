import math

def smallest_mat(str):
    values = []
    counter = 0
    for i in str:
        values.append(ord(i))
        counter += 1
    n = math.ceil(math.sqrt(len(values)))
    matrix = []
    missing = n*n - len(values)
    for i in range(missing):
        values.append(0)
    matrix = []
    index = 0
    for row in range(n):
        current_row = []
        for col in range(n):
            current_row.append(values[index])
            index += 1
        matrix.append(current_row)

    return matrix

print(smallest_mat("abcdefg"))
