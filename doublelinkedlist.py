class Node:
    def __init__(self,next=None, prev=None, data=None):
        self.next=next
        self.prev=prev
        self.data=data


class DoubleLinkedList:
    def __int__(self):
        self.head=None
        self.prev=None

    def print_forward(self):
        current = self.head
        while current:
            print(current.data)
            current=current.next
    def print_backward(self):
        current = self.head
        while current:
            current=current.next
        while current:
            print(current.data)
            current=current.prev
    def insert_at_beginning(self, data):

        node =Node(next=self.head, prev=None, data=data)
        self.head=node

    def insert_at_end(self, data):
        if self.head is None:
            self.head=Node(data)
        itr = self.head
        while itr:
            itr=itr.next
        node= Node(next=None, prev=None, data=data)
        itr.next=node
        node.prev=itr
    def insert_at(self,index,data):
        if index==0:
            node=Node(data,self.head)
            self.head=node
        itr = self.head
        node =Node(data)
        count = 1
        while itr:
            count=count+1
            if count==index:
                node.next=itr.next
                itr.next=node
                node.prev= itr
                break





