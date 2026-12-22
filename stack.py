# HOW CLASSES AND `self` WORK (my GTA 4 analogy)
#
# class Stack:  is the CHARACTER TEMPLATE, like Niko Bellic in GTA 4.
#   It only describes what a Niko has (attributes) and what a Niko can
#   do (methods). Writing the class creates no actual character yet.
#
# s = Stack()   starts a NEW SAVE FILE of Niko.
#   The brackets are what actually build one. Python makes a fresh,
#   blank character and immediately runs __init__ on it.
#
# __init__(self) is character creation for that save file.
#   self.items = []  means "this save file's inventory starts empty".
#
# self = "THIS save file", the specific character being played right now.
#   Inside any method, self is whichever object the method was called on.
#   s.push(4) is secretly Stack.push(s, 4), so self is s.
#   self is not a keyword, just the name everyone agrees to use
#   for that first slot.
#
# self.items = that save file's own INVENTORY (the list, plural).
# item       = the ONE thing being handed over right now (singular).
#   push(self, item) drops one item into self.items.
#
# Two save files, two separate inventories:
#   a = Stack()
#   b = Stack()
#   a.push(99)   # only a's inventory gets 99, b's stays empty
#
# Why bother with a class instead of a plain list passed around?
#   The class bundles the inventory and the moves (push, pop, peek,
#   is_empty) together, so nobody can pass in the wrong list, and every
#   stack carries its own data and its own rules. Interviews ask for it
#   to see that you can design one.



class Stack:
    def __init__(self):
        self.items = []
    def push(self,target):
        self.items.append(target)
        return("push: " , self.items)
    def pop(self):
        if len(self.items)>0:
            top = self.items.pop()
            return("pop: " , top)
        else:
            raise IndexError("pop from empty stack")
    def peek(self):
        if len(self.items)>0:
            print("peek: " , self.items[-1])
        else:
            raise IndexError("pop from empty stack")
    def isempty(self):
        if len(self.items)<1:
            return("isEmpty: " , True)
        else: 
            return("isEmpty: " ,False)



s = Stack()
print(s.push(4))
print(s.push(8))
print(s.push(15))
print(s.push(16))
print(s.push(23))
print(s.push(42))
print(s.pop())
print(s.peek())
print(s.isempty())
print(s.pop())
print(s.pop())
print(s.pop())
print(s.pop())
print(s.pop())
print(s.pop())
