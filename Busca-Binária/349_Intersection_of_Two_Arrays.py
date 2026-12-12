# 349. Intersection of Two Arrays
#
# Given two integer arrays nums1 and nums2, return an array of their intersection. Each element in the result must be unique and you may return the result in any order.
#
# Example 1:
#
# Input: nums1 = [1,2,2,1], nums2 = [2,2]
# Output: [2]
#
# Example 2:
#
# Input: nums1 = [4,9,5], nums2 = [9,4,9,8,4]
# Output: [9,4]
# Explanation: [4,9] is also accepted.


def intersection(nums1: list[int], nums2: list[int]) -> list[int]:
    nums1.sort()
    nums2.sort()
    res = []

    if len(nums1) > len(nums2):
        arr = nums2.copy()
        arr_2 = nums1.copy()
    else:
        arr = nums1.copy()
        arr_2 = nums2.copy()

    while arr:
        high = len(arr_2) - 1
        low = 0
        target = arr.pop()

        while low <= high:
            mid = (high + low) // 2
            if target == arr_2[mid]:
                if target not in res:
                    res.append(target)
                    break
                else:
                    break

            if arr_2[mid] < target:
                low = mid + 1
            else:
                high = mid - 1

    return res


print(intersection([1, 2, 2, 1], [2, 2]))
print(intersection([4, 9, 5], [9, 4, 9, 8, 4]))
