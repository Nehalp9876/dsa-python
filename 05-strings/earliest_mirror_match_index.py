# Problem: Earliest Mirror Match Index
# Given a string s, return the smallest index i
# where s[i] == s[n-i-1].
# If no matching index exists, return -1.
#
# Approach (my version):
# Traverse the string from left to right.
# Compare each character with its mirrored position.
# If a match is found, set ans = 1 and return
# the current index immediately.
# Otherwise, set ans = 0.
# If no match exists, return -1.
#
# Time: O(n)
# Space: O(1)

#
# Key concepts:
# String traversal, mirrored indexing,
# early return, conditional statements.

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        ans = 0

        for i in range(len(s)):
            if s[i] == s[len(s)-i-1]:
                ans = 1
                return i
            else:
                ans = 0

        if ans == 1:
            pass
        else:
            return -1


if __name__ == "__main__":
    sol = Solution()

    print(sol.firstMatchingIndex("abca"))   # 0
    print(sol.firstMatchingIndex("abcd"))   # -1
    print(sol.firstMatchingIndex("abcba"))  # 0
    print(sol.firstMatchingIndex("a"))      # 0
    print(sol.firstMatchingIndex(""))       # -1
