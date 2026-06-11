def binarySearch(arr, key):

    arr.sort()

    low = 0
    high = len(arr) - 1

    while low <= high:

        mid = (low + high) // 2

        if arr[mid] == key:
            return f"Element {key} is found at position {mid + 1}"

        elif arr[mid] < key:
            low = mid + 1

        else:
            high = mid - 1

    return f"Element {key} is not found"

print("\n9. Binary Search")
print(binarySearch([3,4,6,-9,10,8,9,30], 10))
print(binarySearch([3,4,6,-9,10,8,9,30], 100))
