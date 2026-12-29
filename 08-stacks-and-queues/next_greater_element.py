# Problem: Next Greater Element
# Given an array arr, find the nearest greater element
# to the right of each element.
# If no greater element exists, return -1.
#
# Approach (my version):
# Create a result array initialized with -1.
# Traverse each element using an outer loop.
# Use an inner loop to search elements to its right.
# If a greater element is found, store it in the
# result array and break the inner loop.
# Return the result array.
#
# Time: O(n^2)
# Space: O(n) for the result array.
#
# Better ideas to learn:
# Monotonic Stack:
# Traverse the array from right to left.
# Remove elements from the stack that are smaller
# than or equal to the current element.
# The stack's top gives the next greater element.
# Time: O(n), Space: O(n).
#
# Key concepts:
# Arrays, nested loops, next greater element,
# monotonic stack.

class Solution:
    def nextLargerElement(self, arr):
        ar = [-1] * len(arr)

        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                if arr[i] < arr[j]:
                    ar[i] = arr[j]
                    break

        return ar


if __name__ == "__main__":
    sol = Solution()

    print(sol.nextLargerElement([1, 3, 2, 4]))
    # [3, 4, 4, -1]

    print(sol.nextLargerElement([6, 8, 0, 1, 3]))
    # [8, -1, 1, 3, -1]

    print(sol.nextLargerElement([4, 3, 2, 1]))
    # [-1, -1, -1, -1]

    print(sol.nextLargerElement([2, 2, 3]))
    # [3, 3, -1]
