class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self, capacity):
        self.front = None
        self.rear = None
        self.capacity = capacity
        self.size = 0
    # Hàm thêm phần tử vào hàng đợi
    def enqueue(self, value):
        # Kiểm tra hàng đợi có chỗ trống hay không
        if self.size == self.capacity:
            return 'hàng đợi đầy'
        '''
            Nhập thông tin xe gồm có biển số, % pin 
        '''
        piority = 1 # xe ưu tiên có % pin < 20
        piority = 0 # xe thường có % pin >= 20
        if priority == 1:
            high_queue.enqueue(value)
        else:
            normal_queue.enqueue(value)
        
    # Hàm xóa phần tử khỏi hàng đợi
    def dequeue(self):
        # Kiểm tra hàng đợi có rỗng hay không
        if self.front is None:
            return 'hàng đợi rỗng'
        # giá trị phần tử cần xóa
        value = self.front.data
        self.front = self.front.next
        self.size -= 1

# Tạo 2 hàng đợi có độ ưu tiên : ưu tiên, thường 
high_queue = Queue()
normal_queue = Queue()