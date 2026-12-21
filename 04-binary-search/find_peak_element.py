# Problem: Find Peak Element
# Given an integer array arr, return the index of
# any peak element.
# A peak element is greater than its neighbors.
# Boundary elements can also be peaks.
#
# Approach (my version):
# Traverse the array and check each element.
# For the first element, compare with the next element.
# For the last element, compare with the previous element.
# For middle elements, compare with both neighbors.
# Store the indices of all peak elements in pk.
# Return the maximum index from pk.
#
# Time: O(n)
# Space: O(n), because peak indices are stored in a list.
#
# Better ideas to learn:
# 1. Early return:
#    Return the first peak index immediately instead
#    of storing all peak indices.
#    Time: O(n), Space: O(1).

class Solution:
    def findPeakElement(self, arr):
        pk = []

        for i in range(len(arr)):
            if i == 0:
                if len(arr) == 1 or arr[i] > arr[i+1]:
                    pk.append(i)

            elif i == len(arr)-1:
                if arr[i] > arr[i-1]:
                    pk.append(i)

            else:
                if arr[i-1] < arr[i] > arr[i+1]:
                    pk.append(i)

        if len(pk) != 0:
            return max(pk)
        else:
            return -1


if __name__ == "__main__":
    sol = Solution()

    print(sol.findPeakElement([1, 2, 3, 1]))           # 2
    print(sol.findPeakElement([1, 2, 1, 3, 5, 6, 4]))  # 5
    print(sol.findPeakElement([5]))                    # 0
    print(sol.findPeakElement([1, 2, 3, 4, 5]))        # 4
    print(sol.findPeakElement([5, 4, 3, 2, 1]))        # 0
