# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        # two pointers
        slowPointer, fastPointer = head, head.next
        
        # find the middle, exit when fast pointer is null
        while fastPointer is not None:
            slowPointer = slowPointer.next
            if fastPointer.next:
                fastPointer = fastPointer.next.next
            else:
                break

        # middle is the slowPointer.next
        middlePointer = slowPointer.next
        # break the loop to have two seperate lists
        slowPointer.next = None

        # once the middle is found, reverse the list starting from the middle (slow pointer)
        prevNode = None
        currentNodeHead = middlePointer
        while currentNodeHead:
            tempNextNode = currentNodeHead.next
            currentNodeHead.next = prevNode
            prevNode = currentNodeHead
            currentNodeHead = tempNextNode
        
        
        reverseHead = prevNode
        originalHead = head
        # once the list is reversed
        while reverseHead:
            # save a temp original next node
            # save a temp reverse next node
            tempOriginalNext, tempReverseNext = originalHead.next, reverseHead.next 

            # point original.next to reverseHead
            # point reverseHead back to original.next
            originalHead.next = reverseHead
            reverseHead.next = tempOriginalNext

            # point move original to original.next
            originalHead, reverseHead = tempOriginalNext, tempReverseNext


