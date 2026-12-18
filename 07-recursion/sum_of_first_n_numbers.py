# Problem: Sum of First N Numbers
# Given an integer N, return the sum of the
# first N natural numbers using recursion.
#
# Approach (recursive version):
# If N is 0, return 0 (base case).
# Otherwise, return N + sum of the first N-1 numbers.
#
# Time: O(N)
# Space: O(N) due to recursive function calls.

class Solution:
    def NnumbersSum(self, N):
        if N == 0:
            return 0

        return N + self.NnumbersSum(N - 1)


if __name__ == "__main__":
    sol = Solution()

    print(sol.NnumbersSum(4))   # 10
    print(sol.NnumbersSum(5))   # 15
    print(sol.NnumbersSum(10))  # 55
    print(sol.NnumbersSum(1))   # 1
    print(sol.NnumbersSum(0))   # 0
