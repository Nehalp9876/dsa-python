# Problem: Find the Duplicate Number
# Given an array nums containing n+1 integers
# in the range [1, n], return the duplicate number.
# The array must not be modified.
#
# Approach (my version):
# Create an empty list ar to store visited elements.
# Traverse the original array using a for loop.
# If an element is not present in ar, append it.
# Otherwise, return the repeated element.
#
# Time: O(n^2)
# Space: O(n)
#
# Note:
# My approach finds the correct duplicate but does
# not satisfy the problem's complexity constraints.
#
# Better ideas to learn:
# 1. Using a set:
#    Store visited elements in a set.
#    Time: O(n) average, Space: O(n).
#    Still does not satisfy O(1) space.
#
# 2. Floyd's Cycle Detection Algorithm:
#    Use slow and fast pointers to detect a cycle.
#    Find the cycle's starting point, which
#    represents the duplicate number.
#    Time: O(n), Space: O(1).
#
# Key concepts:
# Arrays, duplicate detection, membership checking,
# slow and fast pointers, cycle detection.

class Solution:
    def findDuplicate(self, nums):
        ar = []

        for i in range(len(nums)):
            if nums[i] not in ar:
                ar.append(nums[i])
            else:
                return nums[i]


if __name__ == "__main__":
    sol = Solution()

    print(sol.findDuplicate([1, 3, 4, 2, 2]))  # 2
    print(sol.findDuplicate([3, 1, 3, 4, 2]))  # 3
    print(sol.findDuplicate([2, 2, 2, 2, 2]))  # 2
    print(sol.findDuplicate([1, 1]))           # 1
