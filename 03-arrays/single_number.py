# Problem: Single Number
# Every number appears twice except one. Return the number that appears once.
#
# Approach (my version): collect the unique values, remove one copy of each from nums
#   so only the duplicates remain, then remove those from the unique list.
#   What is left is the single number.
# Time: O(n^2) because "in" and "remove" scan the list   Space: O(n)
# Note: this also changes the input list nums.
#
# Better idea to learn: XOR. a ^ a = 0 and a ^ 0 = a, so XOR-ing every number
#   cancels the pairs and leaves the single one. Time O(n), space O(1).

class Solution:
    def singleNumber(self, nums):
        s1 = []
        for i in nums:
            if i not in s1:
                s1.append(i)
        for i in s1:
            nums.remove(i)
        for i in nums:
            s1.remove(i)
        return s1[0]


if __name__ == "__main__":
    print(Solution().singleNumber([1, 2, 2, 4, 3, 1, 4]))  # 3
