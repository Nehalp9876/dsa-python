# Problem: Search in Rotated Sorted Array-I
# Given a rotated sorted array nums containing distinct
# integers and a target k, return the index of k.
# If the target is not present, return -1.
#
# Approach (my version):
# Traverse the array using a for loop.
# Compare each element with the target k.
# If the element matches, return its index.
# If no match is found, return -1.
#
# Time: O(n)
# Space: O(1)
#
# Better ideas to learn:
# Modified Binary Search:
# Find the middle element of the current search range.
# Determine which half of the array is sorted.
# Check whether the target lies within that sorted half.
# Narrow the search range accordingly.
#
# This achieves O(log n) time and O(1) space.
#
# Key concepts:
# Linear search, rotated sorted arrays,
# binary search, array indexing.

class Solution:
    def search(self, nums, k):
        for i in range(len(nums)):
            if nums[i] == k:
                return i

        return -1


if __name__ == "__main__":
    sol = Solution()

    print(sol.search([4, 5, 6, 7, 0, 1, 2], 0))  # 4
    print(sol.search([4, 5, 6, 7, 0, 1, 2], 3))  # -1
    print(sol.search([1], 1))                    # 0
    print(sol.search([1], 0))                    # -1
    print(sol.search([3, 1], 1))                 # 1
    print(sol.search([5, 6, 7, 1, 2, 3, 4], 6)) # 1
