def is_balanced(s):
    stack = []

    opening = "([{"
    closing = ")]}"
    
    for char in s:
        if char in opening:
            stack.append(char)

        elif char in closing:
            if len(stack) == 0:
                return False

            last = stack.pop()

            if opening.index(last) != closing.index(char):
                return False

    return len(stack) == 0


print(is_balanced("([)]"))
print(is_balanced("(("))       
print(is_balanced(""))  
