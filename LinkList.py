
class Node:
    def __init__(self,val):
        self.val = val
        self.next = None

class SingleLinkList:
    def __init__(self):
        self.head = None

    def append(self,val):
        new_node = Node(val)

        if self.head == None:
            self.head = new_node

        else:
            current = self.head
            while current.next is not None:
                current = current.next

            current.next = new_node

    def traveles(self):
        current = self.head

        if self.head == None:
            print("Single Link List is Empty ! ")

        while current is not None:
            print(current.val,end = " ")
            current = current.next
        print()


    def insert_at(self,val,position):
        new_node = Node(val)

        if position == 0:
            new_node.next = self.head
            self.head = new_node

        else:
            current = self.head
            prev = None
            count = 0

            while current is not None and count < position:
                prev = current
                current = current.next
                count += 1

            prev.next = new_node
            new_node.next = current

    def delete(self,val):
        temp = self.head
        if temp.val == val:
            self.head = temp.next
            return

        else:
            found = False
            preve = None

            while temp is not None:
                if temp.val ==  val:
                    found = True
                    break

                preve = temp
                temp = temp.next

            if found:
                preve.next = temp.next
                return

            else:
                print("Node is Not Found ! ")     
 


s1 = SingleLinkList()
s1.append(21)
s1.append(34)
s1.append(48)
s1.append(60)
s1.insert_at(35,2)
s1.delete(60)
s1.delete(90)
s1.traveles()
        