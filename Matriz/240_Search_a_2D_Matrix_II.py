# 240. Search a 2D Matrix II

# Write an efficient algorithm that searches for a value target in an m x n integer matrix matrix. This matrix has the following properties:

# Integers in each row are sorted in ascending from left to right.
# Integers in each column are sorted in ascending from top to bottom.

# Example 1:

# Input: matrix = [[1,4,7,11,15],[2,5,8,12,19],[3,6,9,16,22],[10,13,14,17,24],[18,21,23,26,30]], target = 5
# Output: true

# Example 2:

# Input: matrix = [[1,4,7,11,15],[2,5,8,12,19],[3,6,9,16,22],[10,13,14,17,24],[18,21,23,26,30]], target = 20
# Output: false


def searchMatrix(matrix: list[list[int]], target: int) -> bool:

    def binary_search(row: list, target) -> bool:
        high = len(row) - 1
        low = 0

        while low <= high:
            mid = (low + high) // 2

            if row[mid] == target:
                return True

            elif row[mid] > target:
                high = mid - 1

            else:
                low = mid + 1

        return False

    for i in matrix:
        if binary_search(i, target):
            return True


print(
    searchMatrix(
        [
            [1, 4, 7, 11, 15],
            [2, 5, 8, 12, 19],
            [3, 6, 9, 16, 22],
            [10, 13, 14, 17, 24],
            [18, 21, 23, 26, 30],
        ],
        5,
    )
)
