# Problem: Majority Element-I
# Given an integer array nums, return the element
# that appears more than n/2 times.
#
# Approach (my version - optimized):
# Create an empty dictionary freq.
# Traverse the array using a for loop.
# Count the occurrences of each element using
# freq.get(i, 0) + 1.
# If an element's frequency exceeds n//2,
# return that element immediately.
#
# Time: O(n) average
# Space: O(n) for the frequency dictionary.
#
# My original approach:
# Used nums.count(i) inside a for loop.
# Time: O(n^2), Space: O(1).
# This caused Time Limit Exceeded (TLE).


class Solution:
    def majorityElement(self, nums):
        freq = {}

        for i in nums:
            freq[i] = freq.get(i, 0) + 1

            if freq[i] > len(nums) // 2:
                return i


if __name__ == "__main__":
    sol = Solution()

    print(sol.majorityElement([3, 2, 3]))          # 3
    print(sol.majorityElement([2, 2, 1, 1, 1, 2, 2]))  # 2
    print(sol.majorityElement([1]))                # 1
    print(sol.majorityElement([5, 5, 5, 2, 3]))    # 5
    print(sol.majorityElement([1, 1, 2]))          # 1
