# 74. Search a 2D Matrix

# You are given an m x n integer matrix matrix with the following two properties:

# Each row is sorted in non-decreasing order.
# The first integer of each row is greater than the last integer of the previous row.

# Given an integer target, return true if target is in matrix or false otherwise.

# You must write a solution in O(log(m * n)) time complexity.

# Example 1:

# Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
# Output: true

# Example 2:

# Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13
# Output: false


def searchMatrix(matrix: list[list[int]], target: int) -> bool:
    linhas = len(matrix) - 1
    low_linhas = 0
    candidate_line = -1

    while low_linhas <= linhas:
        mid = (low_linhas + linhas) // 2

        if matrix[mid][0] <= target <= matrix[mid][-1]:
            candidate_line = mid
            break

        elif matrix[mid][0] > target:
            linhas = mid - 1

        else:
            low_linhas = mid + 1

    line = matrix[candidate_line]
    low = 0
    high = len(line) - 1

    while low <= high:
        mid = (low + high) // 2

        if line[mid] == target:
            return True

        elif line[mid] > target:
            high = mid - 1

        else:
            low = mid + 1

    return False


print(searchMatrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3))
print(searchMatrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13))
