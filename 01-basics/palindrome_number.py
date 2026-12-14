 Problem: Palindrome Number
# Given an integer n, return True if it reads the same
# from left to right and right to left, otherwise False.
#
# Approach (my version):
# Reverse the number digit by digit and compare it with
# the original number.
#
# Time: O(d) where d = number of digits
# Space: O(1)

class Solution:
    def isPalindrome(self, n):
        n2 = 0
        n3 = n

        while n > 0:
            digit = n % 10
            n2 = (10 * n2) + digit
            n = n // 10

        if n3 == n2:
            return True
        else:
            return False


if __name__ == "__main__":
    print(Solution().isPalindrome(121))   # True
    print(Solution().isPalindrome(123))   # False
