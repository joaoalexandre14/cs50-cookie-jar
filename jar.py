class Jar:
    def __init__(self, capacity=12):
        # Validate that capacity is not negative
        if capacity < 0:
            raise ValueError("Capacity cannot be negative")
        self._capacity = capacity
        self._size = 0  # Initialize jar with 0 cookies

    def __str__(self):
        # Return a string with n cookies using string multiplication
        return "🍪" * self.size

    def deposit(self, n):
        # Check if adding n cookies exceeds capacity
        if self.size + n > self.capacity:
            raise ValueError("Exceeds capacity")
        self._size += n

    def withdraw(self, n):
        # Check if there are enough cookies to remove
        if self.size < n:
            raise ValueError("Not enough cookies")
        self._size -= n

    @property
    def capacity(self):
        # Getter for capacity
        return self._capacity

    @property
    def size(self):
        # Getter for current size
        return self._size