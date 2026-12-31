# Problem: Secondary Diagonal Sum
# Given an N x N matrix, return the sum of
# elements on its secondary diagonal.
#
# Approach (my version - optimized):
# Traverse the matrix using a single loop.
# Access diagonal elements using arr[i][N-i-1].
# Add them to the total without modifying the matrix.
#
# Time: O(N)
# Space: O(1)
#
# Previous approach:
# Reversed each row before calculating the diagonal sum.
# Time: O(N^2), Space: O(1).

class Solution:
    def secondaryDiagonalSum(self, arr, N):
        sum = 0

        for i in range(N):
            sum = sum + arr[i][N - i - 1]

        return sum


if __name__ == "__main__":
    sol = Solution()

    print(sol.secondaryDiagonalSum(
        [[1, 2, 3],
         [4, 5, 6],
         [7, 8, 9]], 3
    ))  # 15

    print(sol.secondaryDiagonalSum(
        [[1, 2],
         [3, 4]], 2
    ))  # 5

    print(sol.secondaryDiagonalSum([[7]], 1))  # 7
