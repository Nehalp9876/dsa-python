# Problem: Count the Number of Set Bits
# Given an integer n, return the number of set bits (1s)
# in its binary representation.
#
# Approach (my version):
# Convert the integer into binary using bin().
# Convert the binary representation into a string.
# Traverse each character of the string.
# If the character is '1', increment the counter.
# Return the total count of set bits.
#
# Time: O(log n) for positive integers.
# Space: O(log n) because bin() creates a binary string.

class Solution:
    def countSetBits(self, n: int) -> int:
        cn = 0

        for i in str(bin(n)):
            if i == '1':
                cn += 1

        return cn


if __name__ == "__main__":
    sol = Solution()

    print(sol.countSetBits(5))   # 2
    print(sol.countSetBits(15))  # 4
    print(sol.countSetBits(32))  # 1
