# Problem: Maximum Product of Three Numbers
# Given an integer array nums, return the maximum product
# of any three numbers in the array.
#
# Approach (my version):
# Sort the array and calculate two possible products:
# 1. Product of the three largest numbers.
# 2. Product of the two smallest numbers and the largest number.
# Return the maximum of both.
#
# Time: O(n log n) because of sorting.
# Space: O(n) worst case due to Python's sorting implementation.
class Solution:
    def maximumProduct(self, nums):
        nums.sort()

        max1 = nums[-1]
        max2 = nums[-2]
        max3 = nums[-3]

        res1 = max1 * max2 * max3

        res2 = nums[0] * nums[1] * max1

        return max(res1, res2)


if __name__ == "__main__":
    print(Solution().maximumProduct([1, 2, 3]))          # 6
    print(Solution().maximumProduct([1, 2, 3, 4]))       # 24
    print(Solution().maximumProduct([-10, -10, 1, 3]))  # 300
    print(Solution().maximumProduct([-5, -4, -3]))      # -60
