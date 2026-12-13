# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # breath first seach - queue
        pQueue = deque([p])
        qQueue = deque([q])

        while pQueue:
            pCurrent = pQueue.popleft()
            qCurrent = qQueue.popleft()
            # print(f"pCurrent {pCurrent.val} qCurrent {qCurrent.val}")
            if not qCurrent and not pCurrent:
                continue
          
            if pCurrent and qCurrent:
                if pCurrent.val != qCurrent.val:
                    return False
                else:
                # if p.left:
                    pQueue.append(pCurrent.left)
                # if p.right:
                    pQueue.append(pCurrent.right)
                # if q.left:
                    qQueue.append(qCurrent.left)
                # if q.right:
                    qQueue.append(qCurrent.right)
            else:
                return False

        return True
            


        