# Problem: Maximum Consecutive Ones
# Given a binary array nums, return the maximum number
# of consecutive 1s in the array.
#
# Approach (my version):
# Traverse the array while maintaining a count of the
# current streak of consecutive 1s. Whenever a 0 is
# encountered, reset the count. Keep track of the
# maximum streak seen so far.

class Solution:
    def findMaxConsecutiveOnes(self, nums):
        cn = 0
        maximum = 0

        for i in range(len(nums)):
            if nums[i] == 1:
                cn += 1
                if cn > maximum:
                    maximum = cn
            else:
                cn = 0

        return maximum


if __name__ == "__main__":
    print(Solution().findMaxConsecutiveOnes([1, 1, 0, 1, 1, 1]))  # 3
