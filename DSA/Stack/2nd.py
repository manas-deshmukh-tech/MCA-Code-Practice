#Stack implementation using linkedlist and stack reverse 
class node():
    def __init__(self,val):
        self.data=val
        self.next=None
class stack():
    def __init__(self):
        self.top=None
    def isempty(self):
        return self.top is None
    def push(self,newnode):
        newnode.next=self.top
        self.top=newnode
    def pop(self):
        if self.isempty():
            print("stack empty")
        else:
            temp=self.top
            self.top=self.top.next
            temp=None
    def print(self):
        if self.isempty():
            print("stack empty")
        else:
            print("stack contains")
            temp=self.top
            while temp:
                print(temp.data)
                temp=temp.next
    def reverse(self):
        prev=None
        temp=self.top
        while temp:
            newnode=temp.next
            temp.next=prev
            prev=temp
            temp=newnode
        self.top=prev

s = stack()
s.push(node(1))
s.push(node(2))
s.push(node(3))
s.push(node(4))

s.print()

s.reverse()

print("Reversed stack:")
s.print()
