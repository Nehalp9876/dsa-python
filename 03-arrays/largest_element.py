# Problem: Largest Element in an Array
# Given an integer array nums, return the value of
# the largest element in the array.
#
# Approach (my version):
# Use Python's built-in max() function to find
# the largest element directly.
# Return the maximum value.
#
# Time: O(n)
# Space: O(1)

class Solution:
    def largestElement(self, nums):
        ma = max(nums)

        return ma


if __name__ == "__main__":
    sol = Solution()

    print(sol.largestElement([3, 3, 6, 1]))       # 6
    print(sol.largestElement([3, 3, 0, 99, -40])) # 99
    print(sol.largestElement([-4, -3, 0, 1, -8])) # 1
    print(sol.largestElement([-5, -2, -10]))      # -2
    print(sol.largestElement([7]))                # 7
