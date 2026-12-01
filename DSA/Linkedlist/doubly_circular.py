# Doubly Circular Linked List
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
            new_node.next = self.head
            new_node.prev = self.head
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = new_node
            new_node.prev = temp
            new_node.next = self.head
            self.head.prev = new_node
    def display(self):
        if self.head == None:
            print("Linked list is empty")
        else:
            temp = self.head
            while True:
                print(temp.data, end=" <-> ")
                temp = temp.next
                if temp == self.head:
                    break
            print("(back to head)")
    def insert(self, new_node, pos):
        if pos == 1:
            if self.head == None:
                self.head = new_node
                new_node.next = self.head
                new_node.prev = self.head
            else:
                last = self.head
                while last.next != self.head:
                    last = last.next
                new_node.next = self.head
                new_node.prev = last
                last.next = new_node
                self.head.prev = new_node
                self.head = new_node
        else:
            if self.head == None:
                print("Invalid position")
                return
            temp = self.head
            for i in range(pos - 2):
                temp = temp.next
                if temp.next == self.head:
                    print("Invalid position")
                    return
            new_node.next = temp.next
            new_node.prev = temp
            temp.next.prev = new_node
            temp.next = new_node
    def delete(self, pos):
        if self.head == None:
            print("Linked list is empty")
        elif pos == 1:
            if self.head.next == self.head:
                self.head = None
            else:
                last = self.head.prev
                self.head = self.head.next
                self.head.prev = last
                last.next = self.head
        else:
            temp = self.head
            for i in range(pos - 1):
                temp = temp.next
                if temp == self.head:
                    print("Invalid position")
                    return
            temp.prev.next = temp.next
            temp.next.prev = temp.prev
    def reverse(self):
        if self.head == None:
            print("Linked list is empty")
        elif self.head.next == self.head:
            print("Only one node")
        else:
            temp = self.head
            while True:
                nextnode = temp.next
                temp.next = temp.prev
                temp.prev = nextnode
                temp = nextnode
                if temp == self.head:
                    break
            self.head = self.head.next
list = linkedlist()
n1 = node(10)
n2 = node(20)
n3 = node(30)
n4 = node(40)
list.append(n1)
list.append(n2)
list.append(n3)
list.append(n4)
list.display()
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