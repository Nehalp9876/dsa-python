# Problem: Greatest of Two Numbers
# Given two real numbers a and b, return the
# greatest among them.
# If both numbers are equal, return either one.
#
# Approach (my version):
# Compare a and b using conditional statements.
# If a > b, return a.
# If b > a, return b.
# Otherwise, both numbers are equal, so return a.
#
# Time: O(1)
# Space: O(1)


class Solution:
    def greatestNumber(self, a: float, b: float) -> float:
        if a > b:
            return a
        elif b > a:
            return b
        else:
            return a


if __name__ == "__main__":
    sol = Solution()

    print(sol.greatestNumber(1, 3))       # 3
    print(sol.greatestNumber(10, 5))      # 10
    print(sol.greatestNumber(7, 7))       # 7
    print(sol.greatestNumber(-5, -2))     # -2
    print(sol.greatestNumber(3.5, 2.8))   # 3.5
    print(sol.greatestNumber(0, -10))     # 0
