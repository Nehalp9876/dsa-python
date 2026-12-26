# Problem: Search in a 2D Matrix
# Given a 2D matrix where each row is sorted and
# the first element of each row is greater than
# the last element of the previous row,
# determine whether the target exists.
#
# Approach (my version):
# Initialize a boolean variable as False.
# Traverse the matrix using nested for loops.
# Compare each element with the target.
# If a match is found, set the boolean to True.
# Return the boolean result after traversal.
#
# Time: O(m * n)
# Space: O(1)
#
# Better ideas to learn:
# 1. Early return:
#    Return True immediately when the target is found.
#
# 2. Binary Search:
#    Treat the matrix as a single sorted array.
#    Use binary search without actually flattening it.
#    Convert the middle index into row and column:
#    row = mid // n
#    col = mid % n
#
#    Time: O(log(m * n))
#    Space: O(1)
#
# Key concepts:
# 2D arrays, matrix traversal, linear search,
# binary search, row and column indexing.

class Solution:
    def searchMatrix(self, mat, target):
        bool = False

        for i in range(len(mat)):
            for j in range(len(mat[0])):
                if mat[i][j] == target:
                    bool = True

        return bool


if __name__ == "__main__":
    sol = Solution()

    print(sol.searchMatrix(
        [[1, 3, 5], [7, 9, 11], [13, 15, 17]], 9
    ))  # True

    print(sol.searchMatrix(
        [[1, 3, 5], [7, 9, 11], [13, 15, 17]], 8
    ))  # False

    print(sol.searchMatrix([[5]], 5))  # True
    print(sol.searchMatrix([[5]], 2))  # False
