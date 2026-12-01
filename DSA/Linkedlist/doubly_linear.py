# Doubly Linear Linked List
class node:
    def __init__(self, val):
        self.data = val
        self.prev = None
        self.next = None
class linkedlist:
    def __init__(self):
        self.head = None
    def append(self, new_node):
        if self.head == None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node
            new_node.prev = temp
    def display(self):
        temp = self.head
        if temp == None:
            print("Linked list is empty")
        else:
            while temp:
                print(temp.data, end=" <-> ")
                temp = temp.next
            print("None")
    def count(self):
        count = 0
        temp = self.head
        while temp:
            count = count + 1
            temp = temp.next
        print("Count:", count)
    def sum(self):
        s = 0
        temp = self.head
        while temp:
            s = s + temp.data
            temp = temp.next
        print("Sum:", s)
    def search(self, value):
        temp = self.head
        pos = 1
        while temp:
            if temp.data == value:
                print("Element found at position:", pos)
                return
            temp = temp.next
            pos = pos + 1
        print("Element not found")
    def insert(self, new_node, pos):
        if pos == 1:
            new_node.next = self.head
            if self.head != None:
                self.head.prev = new_node
            self.head = new_node
        else:
            temp = self.head
            if temp == None:
                print("Invalid position")
                return
            for i in range(pos - 2):
                temp = temp.next
                if temp == None:
                    print("Invalid position")
                    return
            if temp == None:
                print("Invalid position")
            else:
                new_node.next = temp.next
                new_node.prev = temp
                if temp.next != None:
                    temp.next.prev = new_node
                temp.next = new_node
    def delete(self, pos):
        if self.head == None:
            print("Linked list is empty")
        elif pos == 1:
            self.head = self.head.next
            if self.head != None:
                self.head.prev = None
        else:
            temp = self.head
            for i in range(pos - 1):
                temp = temp.next
                if temp == None:
                    print("Invalid position")
                    return
            if temp == None:
                print("Invalid position")
            else:
                temp.prev.next = temp.next
                if temp.next != None:
                    temp.next.prev = temp.prev
    def reverse(self):
        temp = self.head
        while temp:
            nextnode = temp.next
            temp.next = temp.prev
            temp.prev = nextnode
            if nextnode == None:
                self.head = temp
            temp = nextnode
    def minimum(self):
        if self.head == None:
            print("Linked list is empty")
        else:
            min = self.head.data
            temp = self.head.next
            while temp:
                if temp.data < min:
                    min = temp.data
                temp = temp.next
            print("Minimum:", min)
    def maximum(self):
        if self.head == None:
            print("Linked list is empty")
        else:
            max = self.head.data
            temp = self.head.next
            while temp:
                if temp.data > max:
                    max = temp.data
                temp = temp.next
            print("Maximum:", max)
    def sort(self):
        temp = self.head
        while temp:
            current = temp.next
            while current:
                if temp.data > current.data:
                    t = temp.data
                    temp.data = current.data
                    current.data = t
                current = current.next
            temp = temp.next
        print("Linked list sorted")
list = linkedlist()
list.append(node(10))
list.append(node(20))
list.append(node(30))
list.append(node(40))
list.display()
list.count()
list.sum()
list.search(30)
list.insert(node(5), 1)
list.insert(node(50), 6)
list.insert(node(25), 3)
list.display()
list.delete(1)
list.delete(5)
list.delete(2)
list.display()
list.reverse()
list.display()
list.minimum()
list.maximum()
list.sort()
list.display()