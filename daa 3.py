def sumCounts(nums):
    n = len(nums)
    total = 0

    for i in range(n):
        distinct = set()

        for j in range(i, n):
            distinct.add(nums[j])
            count = len(distinct)
            total += count * count

    return total

print("\n3. Sum of Squares of Distinct Counts")
print(sumCounts([1,2,1]))
print(sumCounts([1,1]))
