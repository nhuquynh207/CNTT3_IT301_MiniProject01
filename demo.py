class Node:
    def __init__(self,data):
        self.data = data
        self.next =None

class Queue:
    def __init__(self,capacity):
        self.capacity = capacity
        self.front = None
        self.rear = None
        self.size = 0

    def enqueue(self,value):
        new_node = Node(value)
        if self.size == self.capacity:
            return "hàng đợi đầy!"

        """
        Nhập thông tin của xe goomg có biển số,% pin
        """
        priority = 1 #: ưu tiên có % pin <20
        priotity = 0 #:xe thường có % pin >=20

        if priority == 1:
            high_queue.enqueue("29A-123.23")
        else:
            normal_queue.enqueue("29A-123.23")
high_queue = Queue()
normal_queue = Queue()