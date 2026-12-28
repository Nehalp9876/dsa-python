"""
Problem: 518. Counting Elements
Given an integer array arr, count how many elements x there are
such that x + 1 is also in arr. Duplicates are counted separately.

Approach:
- Convert arr into a set for O(1) average lookup.
- Iterate through arr and count each x where x + 1 exists in the set.

Time Complexity: O(n)
Space Complexity: O(n)
"""


class Solution:
    def countElements(self, arr: list[int]) -> int:
        seen = set(arr)
        return sum(1 for x in arr if x + 1 in seen)


if __name__ == "__main__":
    sol = Solution()
    assert sol.countElements([4, 5, 6, 7]) == 3
    assert sol.countElements([1, 1, 2]) == 2
    assert sol.countElements([1, 3, 5]) == 0
    assert sol.countElements([]) == 0
    print("All test cases passed.")
