class DynamicArray:
    
    def __init__(self, capacity: int):
        self.data = []
        self.capacity = capacity
        self.stock = 0

    def get(self, i: int) -> int:
        return self.data[i]

    def set(self, i: int, n: int) -> None:
        self.data[i] = n

    def pushback(self, n: int) -> None:
        self.data.append(n)
        self.stock += 1
        if self.stock > self.capacity:
            self.resize()

    def popback(self) -> int:
        self.stock -= 1
        return self.data.pop()

    def resize(self) -> None:
        self.capacity *= 2

    def getSize(self) -> int:
        return self.stock
    
    def getCapacity(self) -> int:
        return self.capacity