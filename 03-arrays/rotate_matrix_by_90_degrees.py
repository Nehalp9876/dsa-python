# Problem: Rotate Matrix by 90 Degrees
# Given an N x N integer matrix, rotate it
# 90 degrees clockwise in place.
#
# Approach (my version):
# Step 1: Transpose the matrix.
# Swap matrix[i][j] with matrix[j][i].
# Use range(i+1, n) to avoid swapping twice.
#
# Step 2: Reverse each row.
# This converts the transposed matrix into
# a 90-degree clockwise rotated matrix.
#
# Time: O(n^2)
# Space: O(1)

class Solution:
    def rotateMatrix(self, matrix):
        n = len(matrix)

        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for row in matrix:
            row.reverse()

        return matrix


if __name__ == "__main__":
    sol = Solution()

    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    print(sol.rotateMatrix(matrix))
    # [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

    matrix = [
        [1, 2],
        [3, 4]
    ]

    print(sol.rotateMatrix(matrix))
    # [[3, 1], [4, 2]]

    matrix = [[5]]

    print(sol.rotateMatrix(matrix))
    # [[5]]
