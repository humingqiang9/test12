"""A class to manage a queue, named Crystal."""

from collections import deque


class Crystal:
    """A class to manage a queue."""

    def __init__(self):
        """Initialize an empty queue."""
        self._queue = deque()

    def enqueue(self, item):
        """Add an item to the rear of the queue."""
        self._queue.append(item)

    def dequeue(self):
        """Remove and return the item from the front of the queue."""
        if self.is_empty():
            raise IndexError("dequeue from an empty queue")
        return self._queue.popleft()

    def front(self):
        """Return the item at the front of the queue without removing it."""
        if self.is_empty():
            raise IndexError("front from an empty queue")
        return self._queue[0]

    def rear(self):
        """Return the item at the rear of the queue without removing it."""
        if self.is_empty():
            raise IndexError("rear from an empty queue")
        return self._queue[-1]

    def is_empty(self):
        """Check if the queue is empty."""
        return len(self._queue) == 0

    def size(self):
        """Return the number of items in the queue."""
        return len(self._queue)

    def clear(self):
        """Remove all items from the queue."""
        self._queue.clear()

    def __str__(self):
        """Return a string representation of the queue."""
        return f"Crystal({list(self._queue)})"

    def __repr__(self):
        """Return a detailed string representation of the queue."""
        return f"Crystal({list(self._queue)})"


# Example usage:
if __name__ == "__main__":
    crystal_queue = Crystal()
    print("Created an empty queue:", crystal_queue)

    crystal_queue.enqueue(1)
    crystal_queue.enqueue(2)
    crystal_queue.enqueue(3)
    print("Queue after enqueuing 1, 2, 3:", crystal_queue)
    print("Size:", crystal_queue.size())
    print("Front item:", crystal_queue.front())
    print("Rear item:", crystal_queue.rear())

    item = crystal_queue.dequeue()
    print("Dequeued item:", item)
    print("Queue after dequeue:", crystal_queue)

    crystal_queue.clear()
    print("Queue after clear:", crystal_queue)
    print("Is empty?", crystal_queue.is_empty())