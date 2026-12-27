from typing import Self


class QueueUsingStack:

    def __init__(self):
        self.stack1  = []
        self.stack2 = []

    def push(self,data):

        while self.stack1:
            self.stack2.append(self.stack1.pop()) 

        self.stack1.append(data)

        while self.stack2:
            self.stack1.append(self.stack2.pop())

    def pop(self):
        if len(self.stack1) == 0:
            print("stack is empty !")
            return -1

        x = self.stack1.pop()
        return x

    def peek(self):
        if len(self.stack1) == 0:
            print("stack is empty ")
            return -1

        top_element = self.stack1[-1]
        return top_element               