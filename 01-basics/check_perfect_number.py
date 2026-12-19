# Problem: Check for Perfect Number
# Given an integer n, return True if it is a perfect
# number, otherwise return False.
#
# A perfect number is a number whose proper divisors
# (excluding the number itself) add up to the number.
#
# Approach (my version):
# Initialize sum = 0.
# Traverse all numbers from 1 to n-1.
# Check whether each number divides n completely.
# If divisible, add it to the sum.
# Finally, compare the sum with the original number.
#
# Time: O(n)
# Space: O(1)

class Solution:
    def isPerfect(self, n: int) -> bool:
        sum = 0

        for i in range(1, n):
            if n % i == 0:
                sum += i

        if n == sum:
            return True
        else:
            return False


if __name__ == "__main__":
    sol = Solution()

    print(sol.isPerfect(6))     # True
    print(sol.isPerfect(28))    # True
    print(sol.isPerfect(4))     # False
    print(sol.isPerfect(1))     # False
    print(sol.isPerfect(12))    # False
    print(sol.isPerfect(496))   # True
