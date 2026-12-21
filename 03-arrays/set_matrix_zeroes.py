# Problem: Set Matrix Zeroes
# Given an m x n integer matrix, if an element is 0,
# set its entire row and column to 0.
# Modify the matrix in place.
#
# Approach (my version):
# Create two lists to store the row and column indices
# of the original zeros.
# Traverse the matrix and identify all zero elements.
# Store their row indices in rows and column indices in cols.
# Then set all identified rows and columns to zero.
#
# Time: O(m * n)
# Space: O(m + n)

class Solution:
    def setZeroes(self, matrix):
        rows = []
        cols = []

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    rows.append(i)
                    cols.append(j)

        for i in rows:
            matrix[i] = [0] * len(matrix[i])

        for j in cols:
            for k in range(len(matrix)):
                matrix[k][j] = 0


if __name__ == "__main__":
    sol = Solution()

    matrix = [[1, 1, 1],
              [1, 0, 1],
              [1, 1, 1]]

    sol.setZeroes(matrix)
    print(matrix)  # [[1, 0, 1], [0, 0, 0], [1, 0, 1]]

    matrix = [[0, 1, 2, 0],
              [3, 4, 5, 2],
              [1, 3, 1, 5]]

    sol.setZeroes(matrix)
    print(matrix)  # [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]
