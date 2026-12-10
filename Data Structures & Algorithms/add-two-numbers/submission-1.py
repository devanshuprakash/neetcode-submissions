# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        ans=ListNode()
        s=ans
        carry=0
        while l1 and l2 :
            k=l1.val+l2.val+carry
            if k>9:
                d=k//10
                carry=d
                s.val=k%10
            else:
                s.val=k
                carry=0
            if l1.next and l2.next:
                s.next=ListNode()
                s=s.next
            l1=l1.next
            l2=l2.next
        
        print(carry)
        if l1:
            while l1:
                s.next=ListNode()
                s=s.next
                print(l1.val,carry,l1.val+carry)
                k=l1.val+carry
                print(k,l1.val+carry)
                if k>9:
                    d=k//10
                    carry=d
                    s.val=k%10
                else:
                    s.val=k
                    carry=0
                l1=l1.next
        if l2:
            while l2:
                s.next=ListNode()
                s=s.next
                k=l2.val+carry
                print(k)
                if k>9:
                    d=k//10
                    carry=d
                    s.val=k%10
                else:
                    s.val=k
                    carry=0
                l2=l2.next






        if carry==0:
            return ans
        else:
            s.next=ListNode()
            s=s.next
            s.val=carry
            return ans

