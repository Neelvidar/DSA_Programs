# Sort the data using merge sort algorithm [28,17,44,5,10,81,11]

# Merge Sort Algorithm

# Variables to count partitions and comparisons
partitions = 0
comparisons = 0


# Function to divide and sort the array
def merge_sort(arr):

    global partitions

    # If array has only one element, return it
    if len(arr) <= 1:
        return arr

    # Find the middle position
    mid = len(arr) // 2

    # Divide array into two parts
    left = arr[:mid]
    right = arr[mid:]

    partitions += 1

    # Sort both parts recursively
    left = merge_sort(left)
    right = merge_sort(right)

    # Merge both sorted parts
    return merge(left, right)


# Function to merge two sorted arrays
def merge(left, right):

    global comparisons

    result = []

    # Compare elements from both arrays
    while len(left) > 0 and len(right) > 0:

        comparisons += 1

        if left[0] < right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))

    # Add remaining elements
    result.extend(left)
    result.extend(right)

    return result


# Original array
arr = [28, 17, 44, 5, 10, 81, 11]

print("Original Array:", arr)

# Call Merge Sort
sorted_arr = merge_sort(arr)

print("Sorted Array:", sorted_arr)

# Display total partitions and comparisons
print("Total Partitions:", partitions)
print("Total Comparisons:", comparisons)