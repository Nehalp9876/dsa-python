# Problem: Intersection of Three Sorted Arrays
# Given three integer arrays arr1, arr2, and arr3 sorted
# in strictly increasing order, return a sorted array
# containing only integers present in all three arrays.
#
# Approach (my version):
# Traverse the first array and check whether each element
# exists in both the second and third arrays.
# If the element is present in all three, append it
# to the result list.
#
# Time: O(n * (m + k))
# where n, m, k are the lengths of the three arrays.
# Space: O(1) auxiliary space, excluding the result list.
#
# Better ideas to learn:
# Three-pointer approach:
# Use three pointers, one for each sorted array.
# If all three elements match, add the element to the
# result and advance all three pointers.
# Otherwise, advance the pointer pointing to the
# smallest element.
#
# This achieves O(n + m + k) time and O(1) extra space.
#
# Key concept:
# Array intersection using membership checking.
# Since arrays are strictly increasing, the result
# is automatically sorted and contains no duplicates.

class Solution:
    def arraysIntersection(self, arr1, arr2, arr3):
        res = []

        for i in range(len(arr1)):
            if arr1[i] in arr2 and arr1[i] in arr3:
                res.append(arr1[i])
        return res


if __name__ == "__main__":
    sol = Solution()

    print(sol.arraysIntersection(
        [2, 4, 6, 8, 10],
        [4, 6, 8, 12, 14],
        [1, 4, 6, 8, 16]
    ))  # [4, 6, 8]

    print(sol.arraysIntersection(
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ))  # []

    print(sol.arraysIntersection(
        [1, 2, 3],
        [1, 2, 3],
        [1, 2, 3]
    ))  # [1, 2, 3]
