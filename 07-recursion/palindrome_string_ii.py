# Problem: Palindrome String - II
# Check if a string is a palindrome using recursion.
# Comparison is case-sensitive.
#
# Approach (my version):
# Compare the first and last characters.
# Recursively check the remaining substring.
# Return True when 0 or 1 characters remain.
#
# Time: O(n^2) due to string slicing.
# Space: O(n^2) including recursive calls and slices.
#
# Better idea:
# Use recursive two-pointer indexing.
# Time: O(n), Space: O(n).

class Solution:
    def isPalindrome(self, s):
        if len(s) <= 1:
            return True

        if s[0] != s[-1]:
            return False

        return self.isPalindrome(s[1:-1])


if __name__ == "__main__":
    sol = Solution()

    print(sol.isPalindrome("madam"))  # True
    print(sol.isPalindrome("racecar"))  # True
    print(sol.isPalindrome("hello"))  # False
    print(sol.isPalindrome("Madam"))  # False
    print(sol.isPalindrome("a"))  # True
    print(sol.isPalindrome(""))  # True
