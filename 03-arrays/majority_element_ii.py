# Problem: Majority Element-II
# Given an integer array nums of size n, return all
# elements appearing more than n/3 times.
# The output can be returned in any order.
#
# Approach (my version):
# Calculate the frequency limit n/3.
# Create a list ar containing only unique elements.
# Traverse ar and count each element's occurrences
# in nums using Python's count() method.
# If the frequency exceeds n/3, append it to res.
# Return the result list.
#
# Time: O(n^2)
# Space: O(n)
#
# Better ideas to learn:
# 1. Frequency dictionary:
#    Store each element's occurrence count in a dictionary.
#    Time: O(n) average, Space: O(n).


class Solution:
    def majorityElementTwo(self, nums):
        lim = len(nums) / 3
        ar = []
        res = []

        for i in range(len(nums)):
            if nums[i] not in ar:
                ar.append(nums[i])

        for i in range(len(ar)):
            if nums.count(ar[i]) > lim:
                res.append(ar[i])

        return res


if __name__ == "__main__":
    sol = Solution()

    print(sol.majorityElementTwo([1, 2, 1, 1, 3, 2]))  # [1]
    print(sol.majorityElementTwo([3, 2, 3]))           # [3]
    print(sol.majorityElementTwo([1, 2]))              # [1, 2]
    print(sol.majorityElementTwo([1, 1, 1, 2, 2, 2]))  # [1, 2]
    print(sol.majorityElementTwo([1, 2, 3, 4]))        # []
    print(sol.majorityElementTwo([]))                  # []
