class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    def insert(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
    def print_list(self):
        current = self.head
        while current is not None:
            print(current.data)
            current = current.next
    def delete(self, data):
        current = self.head
        if current is not None and current.data == data:
            self.head = current.next
            current = None
            return
        prev = None
        while current is not None and current.data != data:
            prev = current
            current = current.next
        if current is None:
            return
        prev.next = current.next
        current = None
    def search(self, data):
        current = self.head
        while current is not None:
            if current.data == data:
                return True
            current = current.next
        return False
    def reverse(self):
        prev = None
        current = self.head
        while current is not None:
            next = current.next
            current.next = prev
            prev = current
            current = next
        self.head = prev

    def sort(self):
        current = self.head
        index = None
        if self.head is None:
            return
        else:
            while current is not None:
                index = current.next
                while index is not None:
                    if current.data > index.data:
                        temp = current.data
                        current.data = index.data
                        index.data = temp
                    index = index.next
                current = current.next

    def merge(self, list):
        current = self.head
        if current is None:
            self.head = list.head
            return
        while current.next is not None:
            current = current.next
        current.next = list.head
    
    def remove_duplicates(self):
        current = self.head
        if current is None:
            return
        prev = None
        while current is not None:
            if prev is not None and prev.data == current.data:
                prev.next = current.next
                current = None
            else:
                prev = current
            current = prev.next

list = LinkedList()
list.insert(1)
list.insert(2)
list.insert(3)
list.insert(4)
list.insert(5)
list.insert(6)
list.insert(7)
list.insert(8)
list.insert(9)
list.insert(10)
list.insert(11)
list.print_list()
list.reverse()
list.print_list()
list.sort()
list.print_list()
list.delete(5)
list.print_list()
list.search(5)
list.reverse()
list.print_list()
list.merge(list)
list.print_list()
list.remove_duplicates()
list.print_list()