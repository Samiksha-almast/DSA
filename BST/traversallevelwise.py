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
    def level_order(self,rt):
        if rt is None:
            print("BST is empty")
            return
        arr=[]
        cnt=0      #for counting visited node
        arr.append(rt)
        while cnt<len(arr):
            temp=arr[cnt]
            cnt+=1
            print(temp.data,end=" ")
            if temp.left:
                arr.append(temp.left)
            if temp.right:
                arr.append(temp.right)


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
print("Inorder:")
b1.inorder(b1.root)
print("\nLevel order:")
b1.level_order(b1.root)
