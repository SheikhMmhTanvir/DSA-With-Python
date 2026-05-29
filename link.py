class node:
    def __init__(self, data):
        self.data=data
        self.next=None
class linkedlist:
    def __init__(self):
        self.head=None
    def insert(self, data):
        newNode=node(data)
        if self.head is None:
            self.head=newNode
            return
        temp= self.head
        while temp.next:
            temp=temp.next
        temp.next=newNode
    def deleteNode(self, n):
        temp=self.head
        prv=None
        while temp and temp.data!=n:
            prv=temp
            temp=temp.next
        if temp is None:
            return
        if prv is None:
            self.head=temp.next
        else:
            prv.next=temp.next
    def deleteNodeFromNth(self, n): # delete Nth from first
        temp=self.head
        cntlist=self.head
        size=0
        while cntlist:
            size+=1
            cntlist=cntlist.next
        t=size-n
        prv=None
        i=0
        while temp and i!=t:
            i+=1
            prv=temp
            temp=temp.next
        if temp is None:
            return
        if prv is None:
            self.head=temp.next
        else:
            prv.next=temp.next
    
    def reverseLinklist(self):
        temp=self.head
        prv=None
        while temp:
            nextNode=temp.next
            temp.next=prv
            prv=temp
            temp=nextNode
        self.head=prv


    def display(self):
        temp=self.head
        while temp:
            print(temp.data, end=" ")
            temp=temp.next
        print()
ll=linkedlist()
ll.insert(1)
ll.insert(2)
ll.insert(3)
ll.insert(4)
ll.insert(5)

# ll.deleteNodeFromNth(2)
ll.display()
ll.reverseLinklist()
ll.display()
# ll.deleteNode(3)
# ll.display()
