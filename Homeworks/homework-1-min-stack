class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, x):
        self.stack.append(x)

        if len(self.min_stack) == 0:
            self.min_stack.append(x)
        else:
            current_min = self.min_stack[-1]
            self.min_stack.append(min(x, current_min))

    def pop(self):
        if len(self.stack) == 0:
            raise IndexError("Stack is empty")

        self.min_stack.pop()
        return self.stack.pop()

    def top(self):
        if len(self.stack) == 0:
            raise IndexError("Stack is empty")

        return self.stack[-1]

    def get_min(self):
        if len(self.min_stack) == 0:
            raise IndexError("Stack is empty")

        return self.min_stack[-1]

stack = MinStack()

stack.push(3)
stack.push(5)
stack.push(2)

print(stack.get_min())  

stack.pop()

print(stack.get_min())  
print(stack.top())    
