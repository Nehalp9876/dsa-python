# Problem: Search X in sorted array
# Given a sorted array nums and a target, return the index of target, or -1 if not found.
# Approach (first version): linear scan. Remember the index whenever nums[i] == target.
# Time: O(n)   Space: O(1)
# Note: this ignores that the array is sorted. The optimal approach is binary search, O(log n).

class Solution:
    def search(self, nums, target):
        st = -1
        for i in range(len(nums)):
            if nums[i] == target:
                st = i
        return st


if __name__ == "__main__":
    print(Solution().search([-1, 0, 3, 5, 9, 12], 9))  # 4
