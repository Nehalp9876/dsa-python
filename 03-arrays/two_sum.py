# Problem: Two Sum
# Given an array nums and a target, return the indices of the two numbers that add up to target.
# Approach: One pass with a hash map. For each number x, check if (target - x) was already seen.
#           If yes, return its stored index and the current index. Otherwise store x with its index.
# Time: O(n)   Space: O(n)
# (A brute-force double loop would be O(n^2) time and O(1) space.)

class Solution:
    def twoSum(self, nums, target):
        mp = {}
        for i, x in enumerate(nums):
            need = target - x
            if need in mp:
                return [mp[need], i]
            mp[x] = i


if __name__ == "__main__":
    print(Solution().twoSum([1, 6, 2, 10, 3], 7))  # [0, 1]
