# Definition for singly-linked list.
# class ListNode:
from types import prepare_class
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find the middle
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # reverse the second half of the list
        # slow is the middle
        prev = None
        while slow:
            temp = slow.next
            slow.next = prev
            prev = slow
            slow = temp
        
        # reorder the list until fast and curr reaches the half marker
        # prev is the end
        curr = head
        while prev.next:
            temp1 = curr.next
            curr.next = prev
            temp2 = prev.next
            prev.next = temp1
            curr = temp1
            prev = temp2