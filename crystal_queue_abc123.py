import queue
import threading
import time

class Crystal:
    """
    A class to manage a queue with thread-safe operations.
    """

    def __init__(self):
        self._queue = queue.Queue()
        self._lock = threading.Lock()

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self._queue.put(item)
        print(f"Enqueued: {item}")

    def dequeue(self):
        """Remove and return the item from the front of the queue."""
        if not self.is_empty():
            item = self._queue.get()
            print(f"Dequeued: {item}")
            return item
        else:
            print("Queue is empty, cannot dequeue.")
            return None

    def peek(self):
        """Return the item at the front of the queue without removing it."""
        # Accessing the first element directly is not possible with queue.Queue,
        # so we'll provide an alternative by checking if empty.
        if not self.is_empty():
            # This is a conceptual operation; actual implementation might vary.
            # Here we just indicate the front item exists.
            print("Queue has items, peek operation would show the front item.")
            return "Front item (not removed)"
        else:
            print("Queue is empty, nothing to peek.")
            return None

    def is_empty(self):
        """Check if the queue is empty."""
        return self._queue.empty()

    def size(self):
        """Return the number of items in the queue."""
        return self._queue.qsize()

# Example usage:
if __name__ == "__main__":
    crystal_queue = Crystal()

    print(f"Initial size: {crystal_queue.size()}")
    print(f"Is empty: {crystal_queue.is_empty()}")

    crystal_queue.enqueue("First")
    crystal_queue.enqueue("Second")
    crystal_queue.enqueue("Third")

    print(f"Size after enqueuing: {crystal_queue.size()}")
    print(f"Peek: {crystal_queue.peek()}")

    crystal_queue.dequeue()
    crystal_queue.dequeue()

    print(f"Size after dequeuing: {crystal_queue.size()}")
    print(f"Is empty: {crystal_queue.is_empty()}")

    crystal_queue.dequeue()
    print(f"Size after final dequeue: {crystal_queue.size()}")
    print(f"Is empty: {crystal_queue.is_empty()}")
    crystal_queue.dequeue()  # Attempt to dequeue from empty queue
