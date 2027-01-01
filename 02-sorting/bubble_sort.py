# Problem: Bubble Sort
# Sort an array in ascending order using Bubble Sort.
#
# Approach (my version):
# Compare adjacent elements and swap if needed.
# After each pass, the largest element reaches the end.
# Reduce comparisons using n-1-i.
#
# Time: O(n^2)
# Space: O(1)
#
# Better idea:
# Use a swapped flag to stop if no swaps occur.
# Best case: O(n), Worst case: O(n^2).

class Solution:
    def bubbleSort(self, nums):
        for i in range(len(nums)):
            for j in range(len(nums)-1-i):
                if nums[j] > nums[j+1]:
                    temp = nums[j+1]
                    nums[j+1] = nums[j]
                    nums[j] = temp

        return nums


if __name__ == "__main__":
    sol = Solution()

    print(sol.bubbleSort([5, 3, 4, 1, 2]))  # [1, 2, 3, 4, 5]
    print(sol.bubbleSort([3, 2, 1]))        # [1, 2, 3]
    print(sol.bubbleSort([1, 2, 3]))        # [1, 2, 3]
    print(sol.bubbleSort([5, 5, 2, 1]))     # [1, 2, 5, 5]
