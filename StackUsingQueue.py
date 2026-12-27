from collections import deque

class StackUsingQueue:

    def __init__(self):
        self.queue = deque()

    def push(self,data):
        self.queue.append(data)

        for _ in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())

    def pop(self):
        if len(self.queue) == 0:
            print("Stack is empty !")
            return -1
        x = self.queue.popleft()
        return x
    
    def peek(self):
        if len(self.queue) == 0:
            print("Stack is empty !")
            return -1

        x = self.queue[0]
        return x

    



