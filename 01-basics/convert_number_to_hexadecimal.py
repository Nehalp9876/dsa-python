# Problem: Convert a Number to Hexadecimal
# Given an integer num, convert it to its hexadecimal
# representation using lowercase letters (a-f).
# For negative numbers, use 32-bit two's complement.
#
# Approach (my version):
# If the number is negative, add 2^32 to convert it
# into its 32-bit unsigned representation.
# Then use Python's built-in hex() function to
# convert the number into hexadecimal.
# Remove the '0x' prefix using slicing [2:].
#
# Time: O(1) for a fixed 32-bit integer.
# Space: O(1)
#
# Better ideas to learn:
# 1. Use bitwise AND with 0xFFFFFFFF to handle negatives:
#    num = num & 0xFFFFFFFF
#
# 2. Manual hexadecimal conversion:
#    Repeatedly divide the number by 16 and map
#    remainders (0-15) to hexadecimal characters.
#
# Key concepts:
# Bit manipulation, two's complement, number conversion.
#
# Important:
# (1 << 32) means 2^32 = 4294967296.
# Adding this to a negative 32-bit integer produces
# its unsigned representation.

class Solution:
    def toHex(self, num: int) -> str:
        if num < 0:
            num = (1 << 32) + num

        return hex(num)[2:]


if __name__ == "__main__":
    sol = Solution()

    print(sol.toHex(26))           # 1a
    print(sol.toHex(-1))           # ffffffff
    print(sol.toHex(0))            # 0
    print(sol.toHex(16))           # 10
    print(sol.toHex(-26))          # ffffffe6
    print(sol.toHex(255))          # ff
