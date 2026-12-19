# Problem: Check if a Number is a Harshad (Niven) Number
# Given a positive integer n, return True if it is
# a Harshad number, otherwise return False.
#
# A Harshad number is divisible by the sum of its digits.
#
# Approach (my version):
# Store the original number in n2.
# Extract each digit using the modulo operator (% 10).
# Add each digit to num.
# Remove the last digit using integer division (// 10).
# Check if the original number is divisible by num.
#
# Time: O(log n), because we process each digit once.
# Space: O(1)
#
# Better ideas to learn:
# 1. String approach:
#    digit_sum = sum(int(digit) for digit in str(n))
#    return n % digit_sum == 0
#
# 2. Direct boolean return:
#    return n2 % num == 0
#
# Both approaches have O(log n) time complexity.
#
# Key concepts:
# Digit extraction, modulo operator, integer division,
# divisibility rules, number theory.

class Solution:
    def isHarshad(self, n: int) -> bool:
        num = 0
        n2 = n

        while n > 0:
            rem = n % 10
            num += rem
            n = n // 10

        if n2 % num == 0:
            return True
        else:
            return False


if __name__ == "__main__":
    sol = Solution()

    print(sol.isHarshad(18))    # True
    print(sol.isHarshad(21))    # True
    print(sol.isHarshad(19))    # False
    print(sol.isHarshad(12))    # True
    print(sol.isHarshad(1729))  # True
    print(sol.isHarshad(13))    # False
