# Problem: Maximum and Minimum - II
# Given an integer array nums of size N, find the
# maximum and minimum elements using recursion.
#
# Approach (my version):
# Use recursion to compare array elements.
# Base case: When N == 1, return the first element.
# For maximum, compare nums[N-1] with the maximum
# of the first N-1 elements.
# For minimum, compare nums[N-1] with the minimum
# of the first N-1 elements.
#
    def findMaximum(self, nums, N):
        if N == 1:
            return nums[0]

        return max(nums[N-1], self.findMaximum(nums, N-1))

    def findMinimum(self, nums, N):
        if N == 1:
            return nums[0]

        return min(nums[N-1], self.findMinimum(nums, N-1))


if __name__ == "__main__":
    sol = Solution()

    nums = [3, 7, 2, 9, 1]
    print(sol.findMaximum(nums, len(nums)),
          sol.findMinimum(nums, len(nums)))  # 9 1

    nums = [-5, -2, -10, -1]
    print(sol.findMaximum(nums, len(nums)),
          sol.findMinimum(nums, len(nums)))  # -1 -10

    nums = [5]
    print(sol.findMaximum(nums, len(nums)),
          sol.findMinimum(nums, len(nums)))  # 5 5
