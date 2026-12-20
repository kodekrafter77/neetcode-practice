# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev_tail = dummy

        while True:
            kthnode = self.getKthNode(prev_tail, k)
            if not kthnode:
                break

            group_next = kthnode.next
            new_tail = prev_tail.next 
            new_head = self.reverse(new_tail, group_next)

            prev_tail.next = new_head
            prev_tail = new_tail

        return dummy.next

    def reverse(self, start, group_next):
        prev = group_next
        curr = start
        while curr != group_next:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev

    def getKthNode(self, start, k):
        node = start
        while node and k > 0:
            node = node.next
            k -= 1
        return node