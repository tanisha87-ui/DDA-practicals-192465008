def uniqueElements(arr):
    unique = []
    seen = set()

    for num in arr:
        if num not in seen:
            unique.append(num)
            seen.add(num)

    return unique

print("\n7. Unique Elements")
print(uniqueElements([3,7,3,5,2,5,9,2]))
print(uniqueElements([-1,2,-1,3,2,-2]))
print(uniqueElements([1000000,999999,1000000]))
