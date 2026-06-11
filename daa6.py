def sortAndFindMax(arr):
    if len(arr) == 0:
        return "List is empty"

    arr.sort()

    return arr[-1]

print("\n6. Sort and Find Maximum")
print(sortAndFindMax([]))
print(sortAndFindMax([5]))
print(sortAndFindMax([3,3,3,3,3]))
