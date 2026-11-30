class Node:
    def  __init__(self,data):
        self.data = data
        self.next = None
        


class LinkedListQueue:
    def __init__(self):
        self.front_node = None
        self.rear_node = None
        self._size = 0


    def enqueue(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.front_node = new_node
            self.rear_node = new_node

        else:
            self.rear_node.next = new_node
            self.rear_node = new_node
        self._size+=1
    

    def dequeue(self):
        if not self.is_empty():
            data = self.front_node.data
            self.front_node = self.front_node.next
            self._size-=1

        if self.front_node is None:
            self.rear_node = None

        return data
    

    def front(self):
        if not self.is_empty():
            return self.front_node.data
    
    def rear(self):
        if not self.is_empty():
            return self.rear_node.data

    def is_empty(self):
        return not self._size


    def length(self):
        return self._size


    def display(self):
        current = self.front_node

        while current:
            print(current.data, end="->")
            current = current.next
        print("None")


llq = LinkedListQueue()

llq.enqueue(10)
llq.enqueue(20)
llq.enqueue(30)
llq.enqueue(50)
llq.display()
llq.dequeue()

llq.display()
        
