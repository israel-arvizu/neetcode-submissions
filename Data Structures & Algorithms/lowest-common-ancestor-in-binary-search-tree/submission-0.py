# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        # go through the tree, starting at the root
        currentNode = root
        # while we have a tree node
        while currentNode: 
            # if current node is equal to p or q
            if currentNode.val == p.val or currentNode.val == q.val:
                # return the node 
                return currentNode 
            # look for the split, check if p and q split,
            # if p value is smaller
            if p.val < currentNode.val:
                # q value is bigger - SPLIT
                if q.val > currentNode.val:
                    return currentNode
                # else both p and q are smaller - MOVE LEFT
                else:
                    currentNode = currentNode.left
            # if p value is bigger
            else:
                # q value is smaller - SPLIT
                if q.val < currentNode.val:
                    return currentNode
                # q value is bigger - MOVE RIGHT
                else:
                    currentNode = currentNode.right

        # return the root
        return currentNode
