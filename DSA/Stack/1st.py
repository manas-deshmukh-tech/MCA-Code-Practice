#Stack implementation using linkedlist
class node:
    def __init__(self,val):
        self.data=val
        self.next=None
class stack:
    def __init__(self):
        self.top=None
    def isempty(self):
        return self.top is None
    def push(self,newnode):
        newnode.next=self.top
        self.top=newnode
    def pop(self):
        if self.isempty():
            print("stack is empty")
        else:
            temp=self.top
            print("top element",temp.data)
            self.top=self.top.next
            temp=None
    def print(self):
        if self.isempty():
            print("stack is empty")
        else:
            print("stack contains")
            temp=self.top
            while temp:
                print(temp.data)
                temp=temp.next

s=stack()
s.push(node(1))
s.push(node(2))
s.push(node(3))
s.print()
s.pop()
s.print()

