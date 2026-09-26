class DynamicArray:

    def __init__(self, capacity=2):
        self.capacity = capacity
        self.size = 0
        self.array = [None] * capacity

    def append(self, x):
        if self.size == self.capacity:
            new_capacity = self.capacity * 2
            new_array = [None] * new_capacity

            for i in range(self.size):
                new_array[i] = self.array[i]

            self.array = new_array
            self.capacity = new_capacity

        self.array[self.size] = x
        self.size += 1

    def get(self, i):
        if i < 0 or i >= self.size:
            raise IndexError("Index out of range")

        return self.array[i]

    def set(self, i, x):
        if i < 0 or i >= self.size:
            raise IndexError("Index out of range")

        self.array[i] = x


arr = DynamicArray()

arr.append(10)
arr.append(20)

print(arr.size)      
print(arr.capacity)   

arr.append(30)

print(arr.size)      
print(arr.capacity)  

print(arr.get(0))     
print(arr.get(1))    
print(arr.get(2))     

arr.set(1, 99)

print(arr.get(1))   
