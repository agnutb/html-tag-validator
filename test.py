from stack import Stack

s = Stack()

s.push("html")
s.push("body")

print(s.peek())
print(s.pop())
print(s.pop())
print(s.is_empty())