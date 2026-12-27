# Problem: 345. Reverse Vowels of a String
# Platform: LeetCode 75
#
# Given a string s, reverse only its vowels.
# Vowels include a, e, i, o, u in both uppercase
# and lowercase. All other characters remain unchanged.
#
# Approach (my version):
# Convert the string into a list of characters.
# Create a separate list vw to store vowels.
# Traverse the character list and identify vowels.
# Store each vowel in vw and replace its position with 0.
# Reverse the collected vowels using reverse().
# Traverse the character list again.
# Replace each 0 with the next vowel from vw.
# Join the characters back into a string and return it.
#
# Time: O(n)
# Space: O(n)

class Solution(object):
    def reverseVowels(self, s):
        ar= list(s)
        vw=[]
        for i in range(len(ar)):
            vowels = set("aeiouAEIOU")
            if ar[i] in vowels:
                vw.append(ar[i])
                ar[i]=0
        vw.reverse()
        j=0
        for i in range(len(ar)):
            if ar[i]==0:
                ar[i]=vw[j]
                j+=1      
        s="".join(ar)
        return s


if __name__ == "__main__":
    sol = Solution()

    print(sol.reverseVowels("IceCreAm"))  # AceCreIm
    print(sol.reverseVowels("leetcode"))  # leotcede
    print(sol.reverseVowels("hello"))     # holle
    print(sol.reverseVowels("aA"))        # Aa
    print(sol.reverseVowels("xyz"))       # xyz
    print(sol.reverseVowels("AEIOU"))     # UOIEA
