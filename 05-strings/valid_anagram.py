# Problem: Valid Anagram
# Return True if t is an anagram of s (same letters, same counts), otherwise False.
#
# Approach (my version): turn both strings into lists of characters, sort both, compare.
# Time: O(n log n)   Space: O(n)
# Better idea to learn: count each letter with a dictionary (or collections.Counter)
#       and compare the counts, which is O(n) time.

class Solution:
    def anagramStrings(self, s, t):
        s1 = []
        s2 = []
        result = False
        for i in s:
            s1.append(i)
        for j in t:
            s2.append(j)
        s1.sort()
        s2.sort()
        if s1 == s2:
            result = True
        return result


if __name__ == "__main__":
    print(Solution().anagramStrings("anagram", "nagaram"))  # True
