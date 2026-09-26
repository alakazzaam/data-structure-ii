class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

def has_cycle(head):
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)

print(has_cycle(head)) 

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = head.next

print(has_cycle(head))
