from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        '''回文链表 - 快慢指针+反转

        示例: [1,2,2,1] -> True
        时间: O(n), 空间: O(1)
        '''
        if not head or not head.next:
            return True

        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        def reverse(node):
            prev = None
            while node:
                next_temp = node.next
                node.next = prev
                prev = node
                node = next_temp
            return prev

        second_half = reverse(slow.next)
        first_half = head

        while second_half:
            if first_half.val != second_half.val:
                return False
            first_half = first_half.next
            second_half = second_half.next

        return True