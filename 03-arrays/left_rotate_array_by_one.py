# Problem: Left Rotate Array by One
# Given an integer array nums, rotate the array
# to the left by one position.
# Modify the original array without returning anything.
#
# Approach (my version):
# Store the first element in a temporary variable.
# Traverse the array and shift each element
# one position to the left.
# Finally, place the original first element
# at the last position.
#
# Time: O(n)
# Space: O(1)
#
# Better ideas to learn:
# 1. Using slicing:
#    nums[:] = nums[1:] + nums[:1]
#    Time: O(n), Space: O(n)
#
# 2. Using pop() and append():
#    nums.append(nums.pop(0))
#    Time: O(n), Space: O(1)

class Solution:
    def rotateArrayByOne(self, nums):
        fr = nums[0]

        for i in range(len(nums)):
            if i == len(nums) - 1:
                nums[i] = fr
            else:
                nums[i] = nums[i + 1]


if __name__ == "__main__":
    sol = Solution()

    nums = [1, 2, 3, 4, 5]
    sol.rotateArrayByOne(nums)
    print(nums)  # [2, 3, 4, 5, 1]

    nums = [5, 10, 15]
    sol.rotateArrayByOne(nums)
    print(nums)  # [10, 15, 5]

    nums = [7]
    sol.rotateArrayByOne(nums)
    print(nums)  # [7]

    nums = [-1, -2, -3, -4]
    sol.rotateArrayByOne(nums)
    print(nums)  # [-2, -3, -4, -1]
