class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def is_valid_bst(root):
    if root is None:
        return True

    def check(node, low, high):
        if node is None:
            return True

        if node.value <= low or node.value >= high:
            return False

        return (check(node.left, low, node.value) and
                check(node.right, node.value, high))

    return check(root, float("-inf"), float("inf"))


root = Node(5)
root.left = Node(1)
root.right = Node(8)
root.right.left = Node(4)
root.right.right = Node(9)

print(is_valid_bst(root)) 
