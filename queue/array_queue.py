class Queue:
    def __init__(self):
        self.queue = []

    def add(self,data):
        self.queue.append(data)
        return self.queue

    def remove(self):
        if self.queue:
            return self.queue.pop(0)
            

    def dispaly(self):
        print(self.queue)




Q = Queue()

print(Q.add(10))
print(Q.remove())
print(Q.remove())
Q.dispaly()
