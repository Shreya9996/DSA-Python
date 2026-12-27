class StackUsingArray:

    def __init__(self):
        self.items = []

    def push(self,data):
        self.items.append(data)

    def pop(self):
        if len(self.items) == 0 :
            print("Stack is empty ")
            return -1
        return self.items.pop()

    def top(self):
        if len(self.items) == 0:
            print("stack is empty !")
            return -1

        x = self.items[-1]
        return x

    def is_empty(self):
        return len(self.items) == 0


    def size(self):
        return len(self.items)


obj = StackUsingArray()
obj.push(100)
obj.push(200)
obj.push(800)
print(obj.top())
obj.pop()
obj.push(400)
print(obj.size())
print(obj.items)


            