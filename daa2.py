def findIntersectionValues(nums1, nums2):
    set1 = set(nums1)
    set2 = set(nums2)

    answer1 = 0
    answer2 = 0

    for num in nums1:
        if num in set2:
            answer1 += 1

    for num in nums2:
        if num in set1:
            answer2 += 1

    return [answer1, answer2]

print("\n2. Common Elements Between Arrays")
print(findIntersectionValues([2,3,2], [1,2]))
print(findIntersectionValues([4,3,2,3,1], [2,2,5,2,3,6]))
