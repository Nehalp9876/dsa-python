# Problem: Check if a Large Number is Divisible by 9
# Given a string s representing a large non-negative integer,
# return True if the number is divisible by 9, otherwise False.
#
# Approach (my version):
# Traverse the string character by character.
# Convert each digit into an integer and add it to the sum.
# Check whether the total sum is divisible by 9.
# If sum % 9 == 0, return True; otherwise return False.
#
# Time: O(n), where n is the length of the string.
# Space: O(1)
#
# Important:
# A number is divisible by 9 if its digit sum is
# divisible by 9.
# No need to convert the entire string into an integer.

class Solution:
    def isDivisibleBy9(self, s: str) -> bool:
        num = 0

        for i in s:
            num += int(i)

        if num % 9 == 0:
            return True
        else:
            return False


if __name__ == "__main__":
    sol = Solution()

    print(sol.isDivisibleBy9("18"))         # True
    print(sol.isDivisibleBy9("123"))        # False
    print(sol.isDivisibleBy9("999999999"))  # True
    print(sol.isDivisibleBy9("0"))          # True
    print(sol.isDivisibleBy9("123456789"))  # True
    print(sol.isDivisibleBy9("100000000"))  # False
