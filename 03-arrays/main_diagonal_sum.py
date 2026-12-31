# Problem: Main Diagonal Sum
# Given an N x N matrix, return the sum of
# elements on its main diagonal.
#
# Approach (my version - optimized):
# Traverse the diagonal using a single loop.
# Add arr[i][i] to the sum.
#
# Time: O(N)
# Space: O(1)
#
# Better idea:
# This approach is already optimal.

class Solution:
    def mainDiagonalSum(self, arr, N):
        sum = 0

        for i in range(N):
            sum = sum + arr[i][i]

        return sum


if __name__ == "__main__":
    sol = Solution()

    print(sol.mainDiagonalSum([[1, 2, 3],
                               [4, 5, 6],
                               [7, 8, 9]], 3))  # 15

    print(sol.mainDiagonalSum([[1, 2],
                               [3, 4]], 2))  # 5
