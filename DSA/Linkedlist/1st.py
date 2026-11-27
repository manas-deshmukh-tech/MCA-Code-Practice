#Implementation of Singly linkedlist append and display and sum of nodes values
class node:
    def __init__(self,val):
        self.data=val
        self.next=None
class linkedlist:
        def __init__(self):
            self.head=None
        def append(self,new_node):
            if (self.head==None):
                self.head=new_node
            else:
                temp=self.head
                while(temp.next):
                    temp=temp.next
                temp.next=new_node #append new node
        def print(self):
            sum=0
            temp=self.head
            while temp:
                sum+=temp.data
                print(temp.data)
                temp=temp.next
            print("count:",sum)
list=linkedlist()
n1=node(100)
n2=node(200)
n3=node(300)
n4=node(400)
list.append(n1)
list.append(n2)
list.append(n3)
list.append(n4)
list.append(node(500))
list.print()  