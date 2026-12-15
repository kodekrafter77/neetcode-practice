"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        # Create new nodes and put it next to the original node in the first iteration

        node = head

        while node:
            new_node = Node(node.val)
            nxt = node.next
            node.next = new_node
            new_node.next = nxt
            node = nxt
        
        # Copy back the random pointer nodes
        ptr = head
        while ptr:
            ptr.next.random = ptr.random.next if ptr.random else None
            ptr = ptr.next.next
        
        # Separate cloned list from the original list
        ptr_old = head
        ptr_new = head.next
        head_new = head.next

        while ptr_old:
            ptr_old.next = ptr_old.next.next
            ptr_new.next = ptr_new.next.next if ptr_new.next else None
            ptr_old = ptr_old.next
            ptr_new = ptr_new.next


        return head_new
