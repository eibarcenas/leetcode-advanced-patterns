"""
Helper functions for LeetCode problems.
"""

def print_matrix(matrix: list[list[int]]) -> None:
    """
    Prints a 2D matrix nicely.
    """
    for row in matrix:
        print(row)

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
