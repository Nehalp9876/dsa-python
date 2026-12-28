# Problem: Factorial of a Given Number
# Given an integer n, return the factorial of n.
# Factorial is the product of all positive integers
# less than or equal to n.
#
# Approach (my version):
# Initialize mul = 1.
# Traverse numbers from 1 to n using a for loop.
# Multiply each number with mul.
# Return the final product.
#
# Time: O(n)
# Space: O(1)


class Solution:
    def factorial(self, n):
        mul = 1

        for i in range(1, n + 1):
            mul = mul * i

        return mul


if __name__ == "__main__":
    sol = Solution()

    print(sol.factorial(5))   # 120
    print(sol.factorial(4))   # 24
    print(sol.factorial(3))   # 6
    print(sol.factorial(1))   # 1
    print(sol.factorial(0))   # 1
