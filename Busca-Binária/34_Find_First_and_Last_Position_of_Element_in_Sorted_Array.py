# 34. Find First and Last Position of Element in Sorted Array

# Given an array of integers nums sorted in non-decreasing order, find the starting and ending position of a given target value.

# If target is not found in the array, return [-1, -1].

# You must write an algorithm with O(log n) runtime complexity.

# Example 1:

# Input: nums = [5,7,7,8,8,10], target = 8
# Output: [3,4]

# Example 2:

# Input: nums = [5,7,7,8,8,10], target = 6
# Output: [-1,-1]

# Example 3:

# Input: nums = [], target = 0
# Output: [-1,-1]


def searchRange(nums: list[int], target: int) -> list[int]:
    arr = []

    def binary_search(nums, target, flag):
        low = 0
        high = len(nums) - 1
        candidate = -1

        if flag == False:
            while low <= high:
                mid = (low + high) // 2

                if nums[mid] == target:
                    candidate = mid
                    low = mid + 1

                elif nums[mid] < target:
                    low = mid + 1

                else:
                    high = mid - 1

            return candidate

        if flag == True:
            while low <= high:
                mid = (low + high) // 2

                if nums[mid] == target:
                    candidate = mid
                    high = mid - 1

                elif nums[mid] < target:
                    low = mid + 1

                else:
                    high = mid - 1

            return candidate

    result = [
        binary_search(nums, target, True),
        binary_search(nums, target, False),
    ]

    arr.extend(result)

    return arr


print(searchRange([5, 7, 7, 8, 8, 10], 8))
print(searchRange([5, 7, 7, 8, 8, 10], 6))
