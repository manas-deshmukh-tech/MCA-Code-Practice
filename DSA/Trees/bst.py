#Binary Search Tree using Linked List
class Node:
    def __init__(self,value):
        self.data=value
        self.left=None
        self.right=None
class BST:
    def __init__(self):
        self.root=None
    def insert(self,value):
        newnode=Node(value)
        if self.root==None:
            self.root=newnode
        else:
            temp=self.root
            while True:
                if value<temp.data:
                    if temp.left==None:
                        temp.left=newnode
                        break
                    else:
                        temp=temp.left
                elif value>temp.data:
                    if temp.right==None:
                        temp.right=newnode
                        break
                    else:
                        temp=temp.right
                else:
                    print("Duplicate value not allowed")
                    break
    def search(self,value):
        temp=self.root
        while temp:
            if temp.data==value:
                print("Element found")
                return
            elif value<temp.data:
                temp=temp.left
            else:
                temp=temp.right
        print("Element not found")
    def inorder(self,temp):
        if temp:
            self.inorder(temp.left)
            print(temp.data,end=" ")
            self.inorder(temp.right)
    def preorder(self,temp):
        if temp:
            print(temp.data,end=" ")
            self.preorder(temp.left)
            self.preorder(temp.right)
    def postorder(self,temp):
        if temp:
            self.postorder(temp.left)
            self.postorder(temp.right)
            print(temp.data,end=" ")
    def levelorder(self):
        if self.root==None:
            print("Tree is empty")
            return
        q=[]
        q.append(self.root)
        while q:
            temp=q.pop(0)
            print(temp.data,end=" ")
            if temp.left:
                q.append(temp.left)
            if temp.right:
                q.append(temp.right)
    def minimum(self):
        if self.root==None:
            print("Tree is empty")
        else:
            temp=self.root
            while temp.left:
                temp=temp.left
            print("Minimum:",temp.data)
    def maximum(self):
        if self.root==None:
            print("Tree is empty")
        else:
            temp=self.root
            while temp.right:
                temp=temp.right
            print("Maximum:",temp.data)
    def count(self,temp):
        if temp==None:
            return 0
        return 1+self.count(temp.left)+self.count(temp.right)
    def countleaf(self,temp):
        if temp==None:
            return 0
        if temp.left==None and temp.right==None:
            return 1
        return self.countleaf(temp.left)+self.countleaf(temp.right)
    def countinternal(self,temp):
        if temp==None or (temp.left==None and temp.right==None):
            return 0
        return 1+self.countinternal(temp.left)+self.countinternal(temp.right)
    def height(self,temp):
        if temp==None:
            return 0
        leftheight=self.height(temp.left)
        rightheight=self.height(temp.right)
        if leftheight>rightheight:
            return leftheight+1
        else:
            return rightheight+1
    def leafnodes(self,temp):
        if temp:
            if temp.left==None and temp.right==None:
                print(temp.data,end=" ")
            self.leafnodes(temp.left)
            self.leafnodes(temp.right)
    def nonleafnodes(self,temp):
        if temp:
            if temp.left!=None or temp.right!=None:
                print(temp.data,end=" ")
            self.nonleafnodes(temp.left)
            self.nonleafnodes(temp.right)
    def delete(self,value):
        self.root=self.delete_node(self.root,value)
    def delete_node(self,temp,value):
        if temp==None:
            print("Element not found")
            return None
        if value<temp.data:
            temp.left=self.delete_node(temp.left,value)
        elif value>temp.data:
            temp.right=self.delete_node(temp.right,value)
        else:
            if temp.left==None:
                return temp.right
            elif temp.right==None:
                return temp.left
            current=temp.right
            while current.left:
                current=current.left
            temp.data=current.data
            temp.right=self.delete_node(temp.right,current.data)
        return temp
tree=BST()
tree.insert(50)
tree.insert(30)
tree.insert(70)
tree.insert(20)
tree.insert(40)
tree.insert(60)
tree.insert(80)
print("Inorder:")
tree.inorder(tree.root)
print("\nPreorder:")
tree.preorder(tree.root)
print("\nPostorder:")
tree.postorder(tree.root)
print("\nLevel Order:")
tree.levelorder()
print("\n")
tree.search(40)
tree.minimum()
tree.maximum()
print("Total Nodes:",tree.count(tree.root))
print("Leaf Nodes Count:",tree.countleaf(tree.root))
print("Internal Nodes Count:",tree.countinternal(tree.root))
print("Height:",tree.height(tree.root))
print("Leaf Nodes:")
tree.leafnodes(tree.root)
print("\nNon Leaf Nodes:")
tree.nonleafnodes(tree.root)
print("\nAfter Deletion:")
tree.delete(30)
tree.inorder(tree.root)
print()