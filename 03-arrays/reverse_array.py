# Problem: Reverse an Array
# Given an array arr of n elements, reverse the
# array in place without creating another array.
#
# Approach (my version):
# Use Python's built-in reverse() method to
# reverse the original array directly.
# No need to return anything because reverse()
# modifies the existing list.
#
# Time: O(n)
# Space: O(1)

class Solution:
    def reverse(self, arr: list, n: int) -> None:
        arr.reverse()


if __name__ == "__main__":
    sol = Solution()

    arr = [1, 2, 3, 4, 5]
    sol.reverse(arr, len(arr))
    print(arr)  # [5, 4, 3, 2, 1]

    arr = [10, 20, 30]
    sol.reverse(arr, len(arr))
    print(arr)  # [30, 20, 10]
