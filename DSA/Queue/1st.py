#Implementation of linear queue using linledlist and enqueue,dequeue operation
class node:
    def __init__(self,val):
        self.data=val
        self.next=None
class queue:
    def __init__(self):
        self.front=None
        self.rear=None
    def enqueue(self,element):
        newnode=node(element)
        if self.rear is None:
            self.front=self.rear=newnode
            return
        self.rear.next=newnode
        self.rear=newnode
    def dequeue(self):
        if self.rear==None:
            return "Queue is empty"
        temp = self.front
        self.front = temp.next
        if self.front is None:
            self.rear = None
        return temp.data
    def printQueue(self):
        temp = self.front
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()

myQueue = queue()
myQueue.enqueue('A')
myQueue.enqueue('B')
myQueue.enqueue('C')
print("Queue Contains: ", end="")
myQueue.printQueue()
print("Dequeue: ", myQueue.dequeue())
print("Dequeue: ", myQueue.dequeue())
print("Dequeue: ", myQueue.dequeue())
print("Dequeue: ", myQueue.dequeue())
