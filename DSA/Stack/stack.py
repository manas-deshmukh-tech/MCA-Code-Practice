class Node:
    def __init__(self,value):
        self.data=value
        self.next=None
class Stack:
    def __init__(self):
        self.top=None
    def push(self,value):
        newnode=Node(value)
        if self.top==None:
            self.top=newnode
        else:
            newnode.next=self.top
            self.top=newnode
    def pop(self):
        if self.top==None:
            print("Stack is empty")
        else:
            temp=self.top
            print("Popped element:",temp.data)
            self.top=self.top.next
    def peek(self):
        if self.top==None:
            print("Stack is empty")
        else:
            print("Top element:",self.top.data)
    def display(self):
        if self.top==None:
            print("Stack is empty")
        else:
            temp=self.top
            while temp:
                print(temp.data,end=" ")
                temp=temp.next
            print()
    def isempty(self):
        if self.top==None:
            print("Stack is empty")
        else:
            print("Stack is not empty")

    def isfull(self):
        print("Stack is not full")
    def count(self):
        c=0
        temp=self.top
        while temp:
            c=c+1
            temp=temp.next
        print("Count:",c)
    def search(self,value):
        temp=self.top
        pos=1
        while temp:
            if temp.data==value:
                print("Element found at position:",pos)
                return
            temp=temp.next
            pos=pos+1
        print("Element not found")
    def reverse(self):
        prev=None
        temp=self.top
        while temp:
            nextnode=temp.next
            temp.next=prev
            prev=temp
            temp=nextnode
        self.top=prev
    def stack_to_queue(self,q):
        while self.top:
            temp=self.top
            self.top=self.top.next
            q.enqueue(temp.data)
class Queue:
    def __init__(self):
        self.front=None
        self.rear=None
    def enqueue(self,value):
        newnode=Node(value)
        if self.front==None:
            self.front=newnode
            self.rear=newnode
        else:
            self.rear.next=newnode
            self.rear=newnode
    def dequeue(self):
        if self.front==None:
            print("Queue is empty")
        else:
            temp=self.front
            print("Dequeued element:",temp.data)
            self.front=self.front.next
            if self.front==None:
                self.rear=None
    def display(self):
        if self.front==None:
            print("Queue is empty")
        else:
            temp=self.front
            while temp:
                print(temp.data,end=" ")
                temp=temp.next
            print()
s=Stack()
q=Queue()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
print("Stack:")
s.display()
s.peek()
s.count()
s.search(30)
s.isempty()
s.isfull()
s.pop()
print("Stack after pop:")
s.display()
s.reverse()
print("Stack after reverse:")
s.display()
print("Transferring Stack to Queue:")
s.stack_to_queue(q)
print("Queue:")
q.display()
print("Stack after transferring:")
s.display()