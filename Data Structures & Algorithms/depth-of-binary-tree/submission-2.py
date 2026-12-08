# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # using BFS iteritively 
        if not root:
            return 0
        # uses queue
        queue = deque([root])
        depth = 0
        while queue:

            for i in range(len(queue)):
                node = queue.popleft()
                print('node poppped', node)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            depth += 1
            print('depth increased to', depth)
        
        return depth