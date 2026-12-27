
class QueueUsingArray:
    def __init__(self):
        self.items = []

    def enqueue(self,data):
        self.items.append(data)

    def dequeue(self,data):
        if len(self.items) == 0:
            print("queue is empty !")
            return -1

        x = self.items.pop(0)
        return x

    def size(self):
        return len(self.items)

    def front(self):
        if len(self.items) == 0:
            print("queue is empty !")
            return -1
        x = self.items[0]
        return x

    
    def rare(self):
        if len(self.items) == 0:
            print("queue is empty !")
            return -1
        x = self.items[-1]
        return x

    
    def is_empty(self):
        return len(self.items) == 0


obj = QueueUsingArray()

    


    