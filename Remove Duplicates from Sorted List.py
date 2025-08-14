# تعريف العقدة (Node) كما في LeetCode
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def deleteDuplicates(self, head: ListNode) -> ListNode:
        """
        هذه الدالة تزيل العناصر المكررة من قائمة مرتبطة مرتبة.
        """
        current = head
        while current and current.next:
            if current.val == current.next.val:
                # تخطي العنصر المكرر
                current.next = current.next.next
            else:
                current = current.next
        return head

# ----------------------
# مثال للتجربة خارج المنصة
def print_list(head):
    vals = []
    while head:
        vals.append(head.val)
        head = head.next
    print(vals)

# إنشاء قائمة مرتبطة: [1,1,2,3,3]
head = ListNode(1, ListNode(1, ListNode(2, ListNode(3, ListNode(3)))))
solution = Solution()
new_head = solution.deleteDuplicates(head)

print_list(new_head)  # الناتج: [1,2,3]
