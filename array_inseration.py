array = [1, 2, 4, 5, 7, 8]

try:
    position = int(input("Enter the position: "))
    value = int(input("Enter the value: "))
except ValueError as e:
    print(e)
    
n = len(array)
array.append(0)

if 0 <= position < n:
    for i in range(n, position, -1):
        array[i] = array[i-1]
    array[position] = value

print(array)

# left = array[:position]
# right = array[position:]

# left.append(value)

# new_array = left + right

# print(new_array)