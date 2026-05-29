class node:
    def __init__(self, data):
        self.data=data
        self.next=None
class linkedlist:
    def __init__(self):
        self.head=None
    def insert_at_end(self, data):
        new_node=node(data)
        if self.head is None:
            self.head=new_node
            return
        else:
            last=self.head
            while last.next:
                last=last.next
            last.next=new_node
    def insert_at_beg(self, data):
        new_node=node(data)
        new_node.next=self.head
        self.head=new_node
    def display(self):
        current=self.head
        while current:
            print(current.data, end=" ")
            current=current.next
ll=linkedlist()
ll.insert_at_end(2)
ll.insert_at_end(3)
ll.insert_at_end(4)
ll.insert_at_end(5)
ll.insert_at_end(6)

#ll.insert_at_beg(1)
ll.insert_at_beg(1)
ll.insert_at_beg(0)
ll.display()