class node:
    def __init__(self, data):
        self.data = data
        self.next = None

class stack:
    def __init__(self):
        self.start = None
        self.top = None

    def push(self, item):
        nd = node(item)
        if self.top is None:
            self.start = nd
            self.top = nd
            return
        self.top.next = nd
        self.top = nd

    def pop(self):
        if self.top is None:
            print("stack is empty")
            return
        if self.start == self.top:
            self.start = None
            self.top = None
            return
        temp = self.start
        while temp.next != self.top:
            temp = temp.next
        temp.next = None
        self.top = temp
    def display(self):
        temp = self.start
        while temp is not None:
            print(temp.data)
            temp = temp.next