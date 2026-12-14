class DynamicArray:
    
    def __init__(self, capacity: int):
        self.arr = [None] * capacity
        self.capacity = capacity
        self.top = -1

    def get(self, i: int) -> int:
        return self.arr[i]


    def set(self, i: int, n: int) -> None:
        if (self.arr[i] == None):
            self.top += 1
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        if self.capacity == (self.top + 1):
            self.resize()
        self.top += 1
        self.arr[self.top] = n


    def popback(self) -> int:
        temp = self.arr[self.top]
        self.arr[self.top] = None
        self.top -= 1
        return temp

    def resize(self) -> None:
        self.arr = self.arr + [None] * self.capacity
        self.capacity *= 2


    def getSize(self) -> int:
        return self.top + 1
        
    
    def getCapacity(self) -> int:
        return self.capacity

