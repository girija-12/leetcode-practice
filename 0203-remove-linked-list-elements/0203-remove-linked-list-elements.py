# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        dummy=ListNode(-1)
        dummy.next=head
        prev=dummy
        temp=head
        while temp:
            if temp.val!=val:
                prev=temp
                temp=temp.next
            else:
                prev.next=temp.next
                temp=prev.next
        return dummy.next