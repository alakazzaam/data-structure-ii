class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def reverse_list(head):
    prev = None
    curr = head

    while curr is not None:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node
    return prev


head = Node(1)
head.next = Node(2)
head.next.next = Node(3)

head = reverse_list(head)
current = head

while current is not None:
    print(current.data, end=" -> ")
    current = current.next

print("None")
