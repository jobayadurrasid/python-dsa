class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None]*capacity
        self.front_idx = 0
        self.rear_idx = -1
        self._size = 0


    def enqueue(self, data):
        if not self.is_full():
            self.rear_idx = (self.rear_idx + 1)%self.capacity
            self.queue[self.rear_idx] = data

            self._size+=1
    

    def dequeue(self):
        if not self.is_empty():
            data = self.queue[self.front_idx]
            self.queue[self.front_idx] = None
            self.front_idx = (self.front_idx + 1)%self.capacity
            self._size -=1

        return data
    

    def front(self):
        if not self.is_empty():
            return self.queue[self.front_idx]
    
    def rear(self):
        if not self.is_empty():
            return self.queue[self.rear_idx]

    def is_empty(self):
        return not self._size

    def is_full(self):
        return self._size == self.capacity


    def length(self):
        return self._size


    def display(self):
        current = self.front_idx

        for _ in range(self._size):
            print(self.queue[current], end="->")
            current +=1
        print("end")


cq = CircularQueue(5)

cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.enqueue(50)
cq.enqueue(60)
cq.display()
cq.dequeue()

cq.display()
        
