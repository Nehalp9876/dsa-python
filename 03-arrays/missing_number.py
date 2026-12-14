# Problem: Find Missing Number
# nums has n distinct values from the range 0..n. Return the one missing number.
#
# Approach (my version): 
#   Sum formula: the expected sum of 0..n is n*(n+1)//2, so
#       missing = n*(n+1)//2 - sum(nums)      -> O(n) time, O(1) space
#   another possible solution: XOR: XOR all indices and all values; pairs cancel and the missing number remains.
#   A set would also make each lookup O(1).

class Solution:
    def missingNumber(self, nums):
        n= len(nums)
        sums= n*(n+1)//2
        miss = sums - sum(nums)
        return miss


if __name__ == "__main__":
    print(Solution().missingNumber([0, 2, 3, 1, 4]))  # 5
