
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        ptr1, ptr2 = l1, l2
        res: ListNode = ListNode(-1)
        ref: ListNode = res

        carry: int = 0

        while ptr1 or ptr2 or carry:
            v1 = ptr1.val if ptr1 else 0
            v2 = ptr2.val if ptr2 else 0
            curr_sum = v1 + v2 + carry
            carry, val = divmod(curr_sum, 10)
            ref.next = ListNode(val)
            ref = ref.next
            ptr1 = ptr1.next if ptr1 else None
            ptr2 = ptr2.next if ptr2 else None

        return res.next