stack = []
stack.append("A")
stack.append("B")
stack.append("C")
print("Stack after pushing :", stack)
# peek
topElement = stack[-1]
print("Top element of the stack:", topElement)
# pop
popElement = stack.pop()
print("Popped element:", popElement)
# Stack after popping an element
print("Stack after popping an element:", stack)
# isEmpty
isEmpty = not bool(stack)
print("Is the stack empty?", isEmpty)
# Size
size = len(stack)