# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head
        if head == None:
            return None
        
        while curr != None:
            next_node = curr.next
            curr.next = prev

            curr = next_node
            next = next.next
        return prev
