# Problem: Reverse Words in a String (LeetCode 151, LeetCode 75)
# Reverse the order of the words in s. Words are separated by spaces;
# the result must have a single space between words and no leading or trailing spaces.
#
# Approach: s.split() with no argument splits on any run of whitespace and drops
#           leading/trailing spaces. Reverse the list with [::-1] and join with one space.
# Note: an interviewer may ask for a version without split() or join().
#       Practice idea: scan the string from the end and collect words manually.
# Time: O(n)   Space: O(n)

class Solution:
    def reverseWords(self, s):
        return ' '.join(s.split()[::-1])


if __name__ == "__main__":
    print(Solution().reverseWords("  hello   world  "))  # world hello
