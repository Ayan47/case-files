class MinStack:
    def __init__(self):
        self.items = []
        self.mins = []
    def push(self,target):
        self.items.append(target)
        if len(self.mins)<1:
            self.mins.append(target)
        else:
            minval = min(self.mins[-1],target)
            self.mins.append(minval)
         
        return("push: " , self.items)
    def pop(self):
        if len(self.items)>0:
            top = self.items.pop()
            self.mins.pop()
            return("pop: " , top)
        else:
            raise IndexError("pop from empty stack")
    def peek(self):
        if len(self.items)>0:
            return("peek: " , self.items[-1])
        else:
            raise IndexError("pop from empty stack")
    def isempty(self):
        if len(self.items)<1:
            return("isEmpty: " , True)
        else: 
            return("isEmpty: " ,False)
    def get_min(self):
            return self.mins[-1]



# Test 1: your original run, with get_min checks
s = MinStack()
for n in [4, 8, 15, 16, 23, 42]:
    s.push(n)
print(s.get_min())   # 4
print(s.pop())       # 42
print(s.peek())      # 23
print(s.get_min())   # 4
print(s.isempty())   # False
print(s.pop())       # 23
print(s.pop())       # 16
print(s.pop())       # 15
print(s.pop())       # 8
print(s.get_min())   # 4  (only 4 left)
print(s.pop())       # 4
print(s.isempty())   # True

# Test 2: the min moves, this is the real check
m = MinStack()
m.push(5)
print(m.get_min())   # 5
m.push(3)
print(m.get_min())   # 3
m.push(7)
print(m.get_min())   # 3  (7 doesn't beat 3)
print(m.pop())       # 7
print(m.get_min())   # 3
print(m.pop())       # 3
print(m.get_min())   # 5  (min stack rewinds)
m.push(1)
print(m.get_min())   # 1
print(m.pop())       # 1
print(m.get_min())   # 5

# Last check: should raise IndexError
m.pop()              # 5
m.pop()              # IndexError: pop from empty stack
