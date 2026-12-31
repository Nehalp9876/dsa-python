# Problem: Find All Numbers Disappeared in an Array
# Find missing numbers in the range 1 to n.
#
# Approach (my version):
# Convert nums into a set for faster lookup.
# Check numbers from 1 to n and collect missing ones.
#
# Time: O(n) average
# Space: O(n)
#
# Better idea:
# In-place negative marking: O(n) time, O(1) extra space.

class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        ans = []
        nums_set = set(nums)

        for i in range(1, len(nums) + 1):
            if i not in nums_set:
                ans.append(i)

        return ans


if __name__ == "__main__":
    sol = Solution()

    print(sol.findDisappearedNumbers([4, 3, 2, 7, 8, 2, 3, 1]))  # [5, 6]
    print(sol.findDisappearedNumbers([1, 1]))                    # [2]
    print(sol.findDisappearedNumbers([1, 2, 3]))                 # []
