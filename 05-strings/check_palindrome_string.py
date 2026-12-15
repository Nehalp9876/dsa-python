# Problem: Check if String is Palindrome or Not
# Given a string s, return True if the string is a palindrome,
# otherwise return False.
#
# Approach :
# Reverse the string using slicing and compare it with
# the original string.
#
# Time: O(n)
# Space: O(n) because a reversed copy of the string is created.

class Solution:
    def palindromeCheck(self, s):
        rev = s[::-1]

        if rev == s:
            return True
        else:
            return False


if __name__ == "__main__":
    print(Solution().palindromeCheck("madam"))  # True
    print(Solution().palindromeCheck("hello"))  # False
