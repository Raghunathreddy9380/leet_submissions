class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)
        dummy.next = head

        prev = dummy
        curr = head

        while curr and curr.next:
            next = curr.next

            curr.next = next.next
            next.next =curr
            prev.next = next

            prev = curr
            curr = curr.next

        return dummy.next