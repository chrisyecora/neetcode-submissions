# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # get the length
        # length - n = removal node index
        # remove it


        # reverse list
        # reverse it back while counting
        # skip over removal node

        length = 0
        curr = head
        while curr:
            curr = curr.next
            length += 1
        
        index = length - n
        curr = head
        prev = None
        count = 0
        while curr:
            if count == index:
                if prev: 
                    prev.next = curr.next
                else:
                    head = curr.next
                prev = curr
                curr = curr.next
                if curr:
                    curr = curr.next
                return head
            else:
                prev = curr
                curr = curr.next
                count += 1

        return head
        