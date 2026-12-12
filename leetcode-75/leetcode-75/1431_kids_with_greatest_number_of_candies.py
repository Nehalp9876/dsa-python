# Problem: Kids With the Greatest Number of Candies (LeetCode 1431, LeetCode 75)
# For each kid, return True if giving them all extraCandies makes them have
# at least as many candies as the kid with the most.
#
# Approach: find the maximum once, then check candies[i] + extraCandies >= max for each kid.
# Note: my first version called max(candies) inside the loop, which made it O(n^2).
#       Moving it out of the loop makes it O(n).
# Time: O(n)   Space: O(n) for the result list
class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        res=[]
        for i in range(len(candies)): 
            bool= max(candies) <= candies[i]+ extraCandies
            res.append(bool)
        return res


if __name__ == "__main__":
    print(Solution().kidsWithCandies([2, 3, 5, 1, 3], 3))  # [True, True, True, False, True]
