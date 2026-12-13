# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # we are going to go trough the tree BFS
        # for each node
        # we are going to check if this node has the same structure as the subroot
        treeQ = deque([root])

        while treeQ:
            currentNode = treeQ.popleft()
            if currentNode: 
                if currentNode.val == subRoot.val:
                    if self.isSameTree(currentNode, subRoot):
                        return True
                treeQ.extend([currentNode.left, currentNode.right])
        return False


            

    # function to compare if two trees are identical
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]):
        if not p and not q:
            return True
        if not p or not q or p.val != q.val:
            return False
        
        return (self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right))
