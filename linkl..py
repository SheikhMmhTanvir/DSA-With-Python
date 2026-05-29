#Create Node
class node:
    def __init__(self, data):
        self.data=data
        self.next=None
#Now Create linkelist
class list:
    def __init__(self):
        self.head=None
    def insert(self, data):
        newNode=node(data)
        if self.head is None:
            self.head=newNode
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=newNode
    def dply(self):
        temp=self.head
        while temp:
            print(temp.data, end=" ")
            temp=temp.next
ll=list()
ll.insert(1)
ll.insert(2)
ll.insert(1)
ll.insert(2)
ll.dply()
