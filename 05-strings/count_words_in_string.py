# Problem: Count the Number of Words in a Given String
# Given a string s consisting of words and spaces,
# return the number of words in the string.
# A word is a sequence of non-space characters.
#
# Approach (my version):
# Use Python's built-in split() method to divide
# the string into a list of words.
# Then return the length of that list.
#
# Time: O(n)
# Space: O(n) because split() creates a new list.
#
# Key concepts:
# String manipulation, split(), word counting.

class Solution:
    def count_words(self, s: str) -> int:
        ar = s.split()
        return len(ar)


if __name__ == "__main__":
    sol = Solution()

    print(sol.count_words("Hello World"))          # 2
    print(sol.count_words("Python is amazing"))    # 3
    print(sol.count_words("  Hello   World  "))    # 2
    print(sol.count_words(""))                     # 0
    print(sol.count_words("Hello"))                # 1
    print(sol.count_words("   "))                  # 0
