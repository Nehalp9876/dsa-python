# Problem: Reverse a String II
# Given an array of characters s, reverse the string
# in place using O(1) extra memory.
# Do not return anything; modify the original list.
#
# Approach (my version):
# Use Python's built-in reverse() method to reverse
# the character array directly.
#
# Time: O(n)
# Space: O(1)

# Key concept:
# In-place operations modify the original array
# without creating an additional array.

class Solution:
    def reverseString(self, s):
        s.reverse()


if __name__ == "__main__":
    s = ["h", "e", "l", "l", "o"]
    Solution().reverseString(s)
    print(s)  # ['o', 'l', 'l', 'e', 'h']
