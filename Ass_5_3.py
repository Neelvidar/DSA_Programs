# Write a program to accept array elements from user and perform following operations
# a. Create Bubble_Sort Function to sort given array
# b. Create Binary_Search Function to search any elements in the data set

# Bubble Sort Function
def bubble_sort(arr):
    counts = {"passes": 0, "swaps": 0}
    n = len(arr)

    # Repeat the sorting process
    for i in range(n):
        counts["passes"] += 1
        swapped = False

        # Compare adjacent elements
        for j in range(n - i - 1):

            # Swap if first element is greater
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                counts["swaps"] += 1
                swapped = True

        # Stop early if no swaps occurred in this pass
        if not swapped:
            break

    return arr, counts


# Binary Search Function
def binary(arr, target):
    left = 0
    right = len(arr)-1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            left = mid + 1

        else:
            right = mid - 1
    return -1


# Accept array elements from user
n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input(f"Enter element {i + 1}: "))
    arr.append(num)


# Perform Bubble Sort
print("Original Array:", arr)

arr, counts = bubble_sort(arr)

print("Sorted Array:", arr)
print("Total number of passes:", counts["passes"])
print("Total number of swaps:", counts["swaps"])


# Search an element
target = int(input("Enter element to search: "))

result = binary(arr, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")