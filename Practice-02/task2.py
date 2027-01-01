
class Stack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

# Testing Stack
stack = Stack()

stack.push("A")
stack.push("B")

print("Peek:", stack.peek())
print("Pop:", stack.pop())

stack.push("C")

print("Current stack:", stack._items)
print("Size:", stack.size())
print("Is empty:", stack.is_empty()) 


def balanced_parentheses(text):
    stack = Stack()

    for char in text:
        if char == '(':
            stack.push(char)

        elif char == ')':
            if stack.is_empty():
                return False
            stack.pop()

    return stack.is_empty()


print(balanced_parentheses("(a + b)"))
print(balanced_parentheses("((a + b)"))
print(balanced_parentheses("a + b)"))
print(balanced_parentheses("(()())"))
print(balanced_parentheses("((a + b) + (c + d))"))