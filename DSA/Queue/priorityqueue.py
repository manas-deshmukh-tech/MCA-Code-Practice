# Priority Queue using Linked List
class Node:
    def __init__(self,value,priority):
        self.data=value
        self.priority=priority
        self.next=None
class PriorityQueue:
    def __init__(self):
        self.front=None
    def enqueue(self,value,priority):
        newnode=Node(value,priority)
        if self.front==None or priority<self.front.priority:
            newnode.next=self.front
            self.front=newnode
        else:
            temp=self.front
            while temp.next and temp.next.priority<=priority:
                temp=temp.next
            newnode.next=temp.next
            temp.next=newnode
    def dequeue(self):
        if self.front==None:
            print("Priority Queue is empty")
        else:
            temp=self.front
            print("Deleted element:",temp.data)
            self.front=self.front.next
    def peek(self):
        if self.front==None:
            print("Priority Queue is empty")
        else:
            print("Highest priority element:",self.front.data)
            print("Priority:",self.front.priority)
    def display(self):
        if self.front==None:
            print("Priority Queue is empty")
        else:
            temp=self.front
            while temp:
                print(temp.data,"Priority:",temp.priority)
                temp=temp.next
    def isempty(self):
        if self.front==None:
            print("Priority Queue is empty")
        else:
            print("Priority Queue is not empty")
    def isfull(self):
        print("Priority Queue is not full")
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
                print("Priority:",temp.priority)
                return
            temp=temp.next
            pos=pos+1
        print("Element not found")
    def reverse(self):
        prev=None
        temp=self.front
        while temp:
            nextnode=temp.next
            temp.next=prev
            prev=temp
            temp=nextnode
        self.front=prev
    def change_priority(self,value,newpriority):
        temp=self.front
        while temp:
            if temp.data==value:
                temp.priority=newpriority
                break
            temp=temp.next
        if temp==None:
            print("Element not found")
            return
        temp=self.front
        self.front=None
        while temp:
            nextnode=temp.next
            temp.next=None
            if self.front==None or temp.priority<self.front.priority:
                temp.next=self.front
                self.front=temp
            else:
                current=self.front
                while current.next and current.next.priority<=temp.priority:
                    current=current.next
                temp.next=current.next
                current.next=temp
            temp=nextnode
pq=PriorityQueue()
pq.enqueue(10,3)
pq.enqueue(20,1)
pq.enqueue(30,2)
pq.enqueue(40,1)
print("Priority Queue:")
pq.display()
pq.peek()
pq.isempty()
pq.isfull()
pq.count()
pq.search(30)
pq.dequeue()
print("After Dequeue:")
pq.display()
pq.change_priority(10,1)
print("After Changing Priority:")
pq.display()
pq.reverse()
print("After Reverse:")
pq.display()