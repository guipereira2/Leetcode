# 2373. Largest Local Values in a Matrix

# You are given an n x n integer matrix grid.

# Generate an integer matrix maxLocal of size (n - 2) x (n - 2) such that:

# maxLocal[i][j] is equal to the largest value of the 3 x 3 matrix in grid centered around row i + 1 and column j + 1.
# In other words, we want to find the largest value in every contiguous 3 x 3 matrix in grid.

# Return the generated matrix.

# Example 1:

# Input: grid = [[9,9,8,1],
#                [5,6,2,6],
#                [8,2,6,4],
#                [6,2,2,2]]
# Output: [[9,9],[8,6]]

# Explanation: The diagram above shows the original matrix and the generated matrix.
# Notice that each value in the generated matrix corresponds to the largest value of a contiguous 3 x 3 matrix in grid.

# Example 2:

# Input: grid = [[1,1,1,1,1],
#                [1,1,1,1,1],
#                [1,1,2,1,1],
#                [1,1,1,1,1],
#                [1,1,1,1,1]]
# Output: [[2,2,2],[2,2,2],[2,2,2]]
# Explanation: Notice that the 2 is contained within every contiguous 3 x 3 matrix in grid.


def largestLocal(grid: list[list[int]]) -> list[list[int]]:
    n = len(grid)
    arr = []
    res = []
    res_matriz = []

    counter_linha_inicio = 0
    counter_linha_fim = 3

    counter_coluna_inicio = 0
    counter_coluna_fim = 3

    while counter_linha_fim <= n:
        for i in grid[counter_linha_inicio:counter_linha_fim]:
            linha_matriz_interna = i[counter_coluna_inicio:counter_coluna_fim]
            arr.append(linha_matriz_interna)

        counter_coluna_inicio += 1
        counter_coluna_fim += 1

        if counter_coluna_fim > n:
            counter_coluna_inicio = 0
            counter_coluna_fim = 3
            counter_linha_inicio += 1
            counter_linha_fim += 1

    temp_arr = []
    for i in arr:
        temp_arr.append(max(i))
        if len(temp_arr) == 3:
            res.append(max(temp_arr))
            temp_arr = []

    temp_arr_2 = []
    for i in res:
        temp_arr_2.append(i)
        if len(temp_arr_2) == n - 2:
            res_matriz.append(temp_arr_2)
            temp_arr_2 = []

    return res_matriz


print(largestLocal([[9, 9, 8, 1], [5, 6, 2, 6], [8, 2, 6, 4], [6, 2, 2, 2]]))

print(
    largestLocal(
        [
            [1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1],
            [1, 1, 2, 1, 1],
            [1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1],
        ]
    )
)
