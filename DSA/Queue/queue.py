# Queue using Linked List
class Node:
    def __init__(self,value):
        self.data=value
        self.next=None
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
            print("Deleted element:",temp.data)
            self.front=self.front.next
            if self.front==None:
                self.rear=None
    def peek(self):
        if self.front==None:
            print("Queue is empty")
        else:
            print("Front element:",self.front.data)
    def display(self):
        if self.front==None:
            print("Queue is empty")
        else:
            temp=self.front
            while temp:
                print(temp.data,end=" ")
                temp=temp.next
            print()
    def isempty(self):
        if self.front==None:
            print("Queue is empty")
        else:
            print("Queue is not empty")
    def isfull(self):
        print("Queue is not full")
    def count(self):
        c=0
        temp=self.front
        while temp:
            c=c+1
            temp=temp.next
        print("Count:",c)
    def search(self,value):
        temp=self.front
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
        temp=self.front
        self.rear=self.front
        while temp:
            nextnode=temp.next
            temp.next=prev
            prev=temp
            temp=nextnode
        self.front=prev
    def queue_to_stack(self,s):
        while self.front:
            temp=self.front
            self.front=self.front.next
            s.push(temp.data)
        self.rear=None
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
    def display(self):
        if self.top==None:
            print("Stack is empty")
        else:
            temp=self.top
            while temp:
                print(temp.data,end=" ")
                temp=temp.next
            print()
def concatenate(q1,q2):
    if q2.front==None:
        return
    if q1.front==None:
        q1.front=q2.front
        q1.rear=q2.rear
    else:
        q1.rear.next=q2.front
        q1.rear=q2.rear
    q2.front=None
    q2.rear=None
q=Queue()
q2=Queue()
s=Stack()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
print("Queue:")
q.display()
q.peek()
q.isempty()
q.isfull()
q.count()
q.search(30)
q.dequeue()
print("Queue after dequeue:")
q.display()
q.reverse()
print("Queue after reverse:")
q.display()
q2.enqueue(50)
q2.enqueue(60)
q2.enqueue(70)
print("Second Queue:")
q2.display()
concatenate(q,q2)
print("After Concatenation:")
q.display()
print("Second Queue after Concatenation:")
q2.display()
print("Transferring Queue to Stack:")
q.queue_to_stack(s)
print("Stack:")
s.display()
print("Queue after transfer:")
q.display()