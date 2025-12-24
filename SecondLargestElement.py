import array as arr
def secondLargestElement(arr_input):
    if not arr_input or len(arr_input) < 2:
        raise ValueError("The array must contain at least two elements")

    first_largest = second_largest = float('-inf')

    for num in arr_input:
        if num > first_largest:
            second_largest = first_largest
            first_largest = num
        elif first_largest > num > second_largest:
            second_largest = num

    if second_largest == float('-inf'):
        raise ValueError("There is no second largest element in the array")

    return second_largest
print("enter array elements separated by space:")
input_array = list(map(float, input().split()))
second_largest = secondLargestElement(input_array)
print("Second largest element in the array is:", second_largest)
