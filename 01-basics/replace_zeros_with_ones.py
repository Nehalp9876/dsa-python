# Problem: Replace All Zeros With Ones
# Given an integer N, replace every digit 0 with 1
# and return the resulting integer.
#
# Approach (my version):
# Convert the integer into a string.
# Initialize an empty string n2.
# Traverse each character of the string.
# If the character is '0', append '1' to n2.
# Otherwise, append the original character.
# Finally, convert n2 back into an integer.
#
# Time: O(d), where d is the number of digits.
# Space: O(d), because a new string is created.
#
# Better ideas to learn:
# 1. Using replace():
#    return int(str(N).replace('0', '1'))
#
# 2. Mathematical approach:
#    Extract digits using modulo (% 10).
#    Replace zeros with ones and reconstruct
#    the number using place values.
#
# Key concepts:
# String manipulation, type conversion,
# loops, conditional statements.

class Solution:
    def replaceZerosWithOnes(self, N: int) -> int:
        n1 = str(N)
        n2 = ""

        for i in n1:
            if i == '0':
                n2 += '1'
            else:
                n2 += i

        return int(n2)


if __name__ == "__main__":
    sol = Solution()

    print(sol.replaceZerosWithOnes(102003))  # 112113
    print(sol.replaceZerosWithOnes(1000))    # 1111
    print(sol.replaceZerosWithOnes(12345))   # 12345
    print(sol.replaceZerosWithOnes(0))       # 1
    print(sol.replaceZerosWithOnes(9090))    # 9191
    print(sol.replaceZerosWithOnes(100200))  # 111211
