class Node:
    def __init__(self,value):
        self.left = None
        self.data = value
        self.right = None

class BST:
    def __init__(self):
        self.root=None
        self.cnt=0

    def insert(self,new_node):
            if self.root is None:
                self.root=new_node
                self.cnt+=1
            else:
                temp=self.root
                while True:
                    if new_node.data<temp.data:
                        if temp.left is None:
                            temp.left=new_node
                            self.cnt+=1
                            return
                        else:
                            temp=temp.left
                    else:
                        if temp.right is None:
                            temp.right=new_node
                            self.cnt+=1
                            return
                        else:
                            temp=temp.right

    def search(self,rt,value):
        if rt is None:
            return False
        if value==rt.data:
            return True
        elif value<rt.data:
            return self.search(rt.left,value)
        else:
            return self.search(rt.right,value)
        
    def delete(self,rt,value):
            if rt is None:
                return rt
            if value<rt.data:
                rt.left=self.delete(rt.left,value)
            elif value<rt.data:
                rt.right=self.delete(rt.right,value)
            else:
                if rt.left is None:
                    return rt.right
                if rt.right is None:
                    return rt.left
                succ=self.get_successor(rt)
                rt.data=succ.data
                rt.right=self.delete(rt.right,succ.data)
            return rt

    def get_successor(self,temp):
        temp=temp.right
        while temp.left is not None:
            temp=temp.left
        return temp

    def inorder(self,rt):
        if rt is None:
            return

        self.inorder(rt.left)
        print(rt.data,end=" ")
        self.inorder(rt.right)

    def preorder(self,rt):
        if rt is None:
            return

        print(rt.data,end=" ")
        self.preorder(rt.left)
        self.preorder(rt.right)

    def postorder(self,rt):
        if rt is None:
            return

        self.postorder(rt.left)
        self.postorder(rt.right)
        print(rt.data,end=" ")

    def minimum(self,rt):
        if rt is None:
            return None

        while rt.left is not None:
            rt=rt.left
        return rt.data

    def maximum(self,rt):
        if rt is None:
            return None

        while rt.right is not None:
            rt=rt.right

        return rt.data

b1=BST()
b1.insert(Node(150))
b1.insert(Node(100))
b1.insert(Node(200))
b1.insert(Node(75))
b1.insert(Node(125))
b1.insert(Node(175))
b1.insert(Node(250))
b1.insert(Node(60))
b1.insert(Node(90))
b1.insert(Node(110))
print("\n Product IDs in Ascending Order:")
b1.inorder(b1.root)
print("\n Searching for product ID 175:")
if b1.search(b1.root,175):
    print("Product id 175 exists")
else:
    print("Product id 175 does not exist")

b1.root=b1.delete(b1.root,100)
print("\n After deleting product id 100:")
print("Inoder Traversal:")
b1.inorder(b1.root)
print("\nPreorder Traversal:")
b1.preorder(b1.root)

print("\nMinimum Product ID:", b1.minimum(b1.root))
print("Maximum Product ID:", b1.maximum(b1.root))
