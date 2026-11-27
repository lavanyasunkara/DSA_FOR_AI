class Node:
    def __init__(self,data=None,next=None):
        self.data=data
        self.next=next

class LinkedList:
    def __init__(self):
        self.head=None

    def print(self):
        if self.head is None:
            print("Linked List is empty")
            return
        itr = self.head
        llstr=''
        while itr:
            llstr=llstr+str(itr.data)+'-->'
            itr=itr.next
        print(llstr)

    def get_length(self):
        itr = self.head
        count = 0
        while itr:
            count=count+1
            itr=itr.next
        return count

    def insert_at_beginning(self,data):
        node =Node(data,self.head)
        self.head=node

    def insert_at_end(self,data):
        if self.head is None:
            self.head=Node(data,None)
            return
        itr = self.head
        while itr.next:
            itr=itr.next
        itr.next=Node(data,None)
    def insert_at(self,index,data):
        if index<0 or index>self.get_length():
            print("Index out of range")
            return

        if index==0:
            node = Node(data, self.head)
            self.head=node
        itr = self.head
        count=0
        while itr:
            if count==index-1:
                node=Node(data,itr.next)
                itr.next = node
                break
            count=count+1

    def remove_at(self,index):
        if index<0 or index>self.get_length():
            print("Index out of range")
            return
        if index==0:
            self.head =self.head.next
            return
        itr = self.head
        count=0
        while itr:
            if count==index-1:
                itr.next=itr.next.next
                break
            count=count+1
            itr=itr.next
    def insert_values(self,list_data):
        self.head= None
        for data in list_data:
            self.insert_at_end(data)

    def insert_after_value(self, data_after, data_to_insert):
        itr = self.head
        node = Node(data_to_insert)
        while itr:
            if itr.data==data_after:
                node.next=itr.next
                itr.next=node
                break
            itr=itr.next

    def remove_by_value(self, data):
        if self.head is None:
            return

        if self.head.data==data:
            self.head=self.head.next
            return
        itr = self.head
        while itr.next:
            if itr.next.data==data:
                itr.next=itr.next.next
                break
            itr=itr.next


ll = LinkedList()
ll.insert_values(["banana","mango","grapes","orange"])
ll.print()
ll.insert_after_value("mango","apple") # insert apple after mango
ll.print()
ll.remove_by_value("orange") # remove orange from linked list
ll.print()
ll.remove_by_value("figs")
ll.print()
ll.remove_by_value("banana")
ll.remove_by_value("mango")
ll.remove_by_value("apple")
ll.remove_by_value("grapes")
ll.print()








