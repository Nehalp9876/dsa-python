# Problem: Count of Prime Numbers till N
# Given an integer n, return the number of prime
# numbers in the range [1, n] inclusive.
#
# A prime number has exactly two divisors:
# 1 and itself.
#
# Approach (my version):
# Initialize cn = 0 to count prime numbers.
# Traverse all numbers from 2 to n.
# Initialize pm = 0 for each number.
# If the number is 2, increment the prime count.
# Otherwise, check divisibility from 2 to i-1.
# If any divisor is found, set pm = 1.
# If pm remains 0, the number is prime.
# Increment cn and return the final count.
#
# Time: O(n^2)
# Space: O(1)
#
# Better ideas to learn:
# 1. Square root optimization:
#    Check divisors only up to sqrt(i).
#    Stop immediately when a divisor is found.
#    Time: O(n * sqrt(n)), Space: O(1).

class Solution:
    def primeUptoN(self, n):
        cn = 0

        for i in range(2, n + 1):
            pm = 0

            if i == 2:
                cn += 1
            else:
                for j in range(2, i):
                    if i % j == 0:
                        pm = 1

                if pm == 0:
                    cn += 1

        return cn


if __name__ == "__main__":
    sol = Solution()

    print(sol.primeUptoN(10))  # 4
    print(sol.primeUptoN(20))  # 8
    print(sol.primeUptoN(5))   # 3
    print(sol.primeUptoN(2))   # 1
    print(sol.primeUptoN(1))   # 0
    print(sol.primeUptoN(30))  # 10
