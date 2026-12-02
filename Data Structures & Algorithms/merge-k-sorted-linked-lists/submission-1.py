# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        vals = []

        for i in range(len(lists)):
            head = lists[i]

            while head:
                vals.append(head.val)
                head = head.next

        vals.sort()
        
        new = ListNode()
        head = new

        for i in range(len(vals)):
            head.next = ListNode(vals[i])
            head = head.next

        head = new.next

        return head