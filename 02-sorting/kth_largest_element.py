# Problem: K-th Largest Element in an Array
# Given an array nums and an integer k, return the kth largest element.
# Approach (first version): copy the array, sort it ascending, reverse it, return index k-1.
# Time: O(n log n)   Space: O(n) for the copy
# Better ideas to learn later: a min-heap of size k gives O(n log k);
# quickselect gives O(n) on average.

class Solution:
    def kthLargestElement(self, nums, k):
        res = []
        for i in nums:
            res.append(i)
        res.sort()
        res.reverse()
        return res[k - 1]


if __name__ == "__main__":
    print(Solution().kthLargestElement([1, 2, 3, 4, 5], 2))  # 4
