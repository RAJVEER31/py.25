import array as arr
def maxArrayMin(arr_input):
    if not arr_input:
        raise ValueError("The array is empty")

    max_value = arr_input[0]
    min_value = arr_input[0]

    for num in arr_input:
        if num > max_value:
            max_value = num
        if num < min_value:
            min_value = num

    return max_value, min_value
print("enter array elements separated by space:")
input_array = list(map(float, input().split()))
max_value, min_value = maxArrayMin(input_array)
print("Maximum element in the array is:", max_value)
print("Minimum element in the array is:", min_value)
