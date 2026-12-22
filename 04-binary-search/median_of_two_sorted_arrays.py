# Problem: Median of Two Sorted Arrays
# Given two sorted arrays arr1 and arr2, return the
# median of the combined sorted array.
#
# Approach (my version):
# Combine both arrays into a single array.
# Sort the combined array in ascending order.
# Calculate the length of the combined array.
#
# If the length is even:
# Find the two middle elements and return their average.
#
# If the length is odd:
# Return the middle element directly.
#
# Time: O((m+n) log(m+n)) because of sorting.
# Space: O(m+n) because a new array is created.
#
# Key concepts:
# Arrays, sorting, median calculation,
# binary search, array merging.

class Solution:
    def median(self, arr1, arr2):
        arr = arr1 + arr2
        arr.sort()

        l1 = len(arr)

        if l1 % 2 == 0:
            med1 = (arr[(l1//2)-1] + arr[l1//2]) / 2
        else:
            med1 = arr[((l1+1)//2)-1]

        return med1


if __name__ == "__main__":
    sol = Solution()

    print(sol.median([2, 4, 6], [1, 3, 5]))   # 3.5
    print(sol.median([2, 4, 6], [1, 3]))      # 3
    print(sol.median([1, 2], [3, 4]))         # 2.5
    print(sol.median([1, 3], [2]))            # 2
    print(sol.median([0, 0], [0, 0]))         # 0.0
    print(sol.median([], [1]))               # 1
