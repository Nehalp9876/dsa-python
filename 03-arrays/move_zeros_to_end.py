# Problem: Move Zeros to End
# Given an integer array nums, move all zeros to
# the end while maintaining the relative order
# of non-zero elements.
# Modify the original array in place.
#
# Approach (my version - optimized):
# Use two pointers i and j.
# Pointer i traverses the entire array.
# Pointer j tracks the next position for a
# non-zero element.
# Whenever nums[i] is non-zero, swap it with
# nums[j] and increment j.
#
# Time: O(n)
# Space: O(1)
#
# My original approach:
# Used nested loops to shift elements left
# whenever a zero was encountered.
# Time: O(n^2), Space: O(1).
# This caused Time Limit Exceeded (TLE).
#
# Better ideas to learn:
# 1. Two-pass approach:
#    First copy non-zero elements to the front.
#    Then fill the remaining positions with zeros.
#    Time: O(n), Space: O(1).

class Solution:
    def moveZeroes(self, nums):
        j = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[j], nums[i] = nums[i], nums[j]
                j += 1


if __name__ == "__main__":
    sol = Solution()

    nums = [0, 1, 0, 3, 12]
    sol.moveZeroes(nums)
    print(nums)  # [1, 3, 12, 0, 0]

    nums = [0, 0, 1, 2, 3, 4, 0, 6]
    sol.moveZeroes(nums)
    print(nums)  # [1, 2, 3, 4, 6, 0, 0, 0]

    nums = [0, 0, 0]
    sol.moveZeroes(nums)
    print(nums)  # [0, 0, 0]

    nums = [1, 2, 3]
    sol.moveZeroes(nums)
    print(nums)  # [1, 2, 3]

    nums = [0]
    sol.moveZeroes(nums)
    print(nums)  # [0]
