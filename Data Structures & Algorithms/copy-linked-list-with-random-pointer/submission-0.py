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
        
        numMap = {}

        curr = head

        while curr:
            numMap[curr] = Node(curr.val)
            curr = curr.next

        # Pass 2: your code goes here

        curr = head
        while curr:
            copy = numMap[curr]

            copy.next = numMap.get(curr.next)
            copy.random = numMap.get(curr.random)
            curr = curr.next

        return numMap.get(head)

