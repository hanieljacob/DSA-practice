# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head
        while fast != None and fast.next != None:
            slow = slow.next
            fast = fast.next.next
        
        prev = None
        while slow != None:
            next = slow.next
            slow.next = prev
            prev = slow
            slow = next
        
        while prev.next != None:
            head_next = head.next
            prev_next = prev.next
            head.next = prev
            prev.next = head_next
            prev = prev_next
            head = head_next