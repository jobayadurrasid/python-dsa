class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self,data):
        self.queue.append(data)
        return self.queue

    def dequeue(self):
        if self.queue:
            return self.queue.pop(0)
            

    def dispaly(self):
        print(self.queue)

    def size(self):
        return len(self.queue)

    def is_empty(self):
        return not self.queue




Q = Queue()

print(Q.enqueue(10))
print(Q.dequeue())
print(Q.dequeue())
Q.dispaly()
