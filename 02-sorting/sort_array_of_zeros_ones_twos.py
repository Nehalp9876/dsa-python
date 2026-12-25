# Problem: Sort an Array of 0's, 1's and 2's
# Given an array nums containing only 0, 1, and 2,
# sort it in non-decreasing order.
# Modify the original array without creating a copy.
#
# Approach (my version):
# Use Python's built-in sort() method to sort
# the array directly in ascending order.
# The original array is modified in place.
# No return statement is required.
#
# Time: O(n log n) worst case.
# Space: O(n) worst case due to Python's sorting
# implementation.


class Solution:
    def sortZeroOneTwo(self, nums):
        nums.sort()


if __name__ == "__main__":
    sol = Solution()

    nums = [1, 0, 2, 1, 0]
    sol.sortZeroOneTwo(nums)
    print(nums)  # [0, 0, 1, 1, 2]

    nums = [2, 2, 0, 1, 0]
    sol.sortZeroOneTwo(nums)
    print(nums)  # [0, 0, 1, 2, 2]
