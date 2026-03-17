from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        '''K个一组翻转链表

        示例: [1,2,3,4,5], k=2 -> [2,1,4,3,5]
        时间: O(n), 空间: O(1)
        '''
        def reverse(start, end):
            prev, curr = None, start
            while curr != end:
                next_temp = curr.next
                curr.next = prev
                prev = curr
                curr = next_temp
            return prev

        dummy = ListNode(0, head)
        prev_group = dummy

        while True:
            kth = prev_group
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            next_group = kth.next
            first = prev_group.next

            prev_group.next = reverse(first, next_group)
            first.next = next_group
            prev_group = first