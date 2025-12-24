import array as arr
def meanArrayMedian(arr_input):
    if not arr_input:
        raise ValueError("The array is empty")

    n = len(arr_input)
    mean_value = sum(arr_input) / n

    sorted_arr = sorted(arr_input)
    if n % 2 == 1:
        median_value = sorted_arr[n // 2]
    else:
        median_value = (sorted_arr[n // 2 - 1] + sorted_arr[n // 2]) / 2

    return mean_value, median_value
print("enter array elements separated by space:")
input_array = list(map(float, input().split()))
mean_value, median_value = meanArrayMedian(input_array)
print("Mean of the array is:", mean_value)
print("Median of the array is:", median_value)
