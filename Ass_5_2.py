# 2. Write a program to accept array elements from user and 
# write a quick sort function to sort the array elements

def partition(arr, low, high, counts):
    """Partitions arr[low..high] around the last element as pivot and counts partitions and swaps."""
    counts["partitions"] += 1
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            if i != j:
                arr[i], arr[j] = arr[j], arr[i]
                counts["swaps"] += 1

    # Place pivot in its correct sorted position
    if i + 1 != high:
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        counts["swaps"] += 1

    return i + 1


def quicksort(arr, low=0, high=None, counts=None):
    if counts is None:
        counts = {"partitions": 0, "swaps": 0}
    if high is None:
        high = len(arr) - 1

    if low < high:
        pi = partition(arr, low, high, counts)
        quicksort(arr, low, pi - 1, counts)
        quicksort(arr, pi + 1, high, counts)

    return arr, counts


# Accept array elements
n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input(f"Enter element {i + 1}: "))
    arr.append(num)

print("Original Array:", arr)

result, counts = quicksort(arr.copy())

print("Sorted Array:", result)
print("Total number of partitions:", counts["partitions"])
print("Total number of swaps:", counts["swaps"])