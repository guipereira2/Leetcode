# 287. Find the Duplicate Number

# Given an array of integers nums containing n + 1 integers where each integer is in the range [1, n] inclusive.

# There is only one repeated number in nums, return this repeated number.

# You must solve the problem without modifying the array nums and using only constant extra space.

# Example 1:

# Input: nums = [1,3,4,2,2]
# Output: 2

# Example 2:

# Input: nums = [3,1,3,4,2]
# Output: 3

# Example 3:

# Input: nums = [3,3,3,3,3]
# Output: 3


def findDuplicate(nums: list[int]) -> int:
    count: dict[int, int] = {}
    for i in nums:
        if i not in count:
            count[i] = 1
        else:
            count[i] += 1

    for x, y in count.items():
        if y >= 2:
            return x


print(findDuplicate([1, 3, 4, 2, 2]))
