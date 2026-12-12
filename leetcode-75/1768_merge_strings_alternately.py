# Problem: Merge Strings Alternately (LeetCode 1768, LeetCode 75)
# Merge word1 and word2 by alternating letters, starting with word1.
# Append any leftover letters from the longer word at the end.
#
# Approach: alternate while both words still have letters,
#           then append whatever is left of each (slicing gives an empty string if none).
# Note: my first attempt failed when one word was exactly 1 letter longer
#       (I used > instead of >= and an off-by-one range). This is the cleaner version I studied afterwards.
# Time: O(n + m)   Space: O(n + m)

class Solution:
    def mergeAlternately(self, word1, word2):
        res = []
        i = 0
        while i < len(word1) and i < len(word2):
            res.append(word1[i])
            res.append(word2[i])
            i += 1
        res.append(word1[i:])
        res.append(word2[i:])
        return "".join(res)


if __name__ == "__main__":
    print(Solution().mergeAlternately("abc", "pqr"))  # apbqcr
