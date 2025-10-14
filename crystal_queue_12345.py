import queue
import json


class Crystal:
    """
    A class to manage a queue and save/load its state to/from a JSON file.
    """

    def __init__(self):
        self._queue = queue.Queue()

    def add(self, item):
        """Adds an item to the back of the queue."""
        self._queue.put(item)

    def remove(self):
        """Removes and returns the item from the front of the queue."""
        if not self._queue.empty():
            return self._queue.get()
        else:
            raise IndexError("Queue is empty")

    def is_empty(self):
        """Checks if the queue is empty."""
        return self._queue.empty()

    def size(self):
        """Returns the number of items in the queue."""
        return self._queue.qsize()

    def save_to_file(self, filename):
        """Saves the current state of the queue to a JSON file."""
        items = []
        temp_queue = queue.Queue()
        while not self._queue.empty():
            item = self._queue.get()
            items.append(item)
            temp_queue.put(item)

        # Restore the original queue
        while not temp_queue.empty():
            self._queue.put(temp_queue.get())

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(items, f)

    def load_from_file(self, filename):
        """Loads the queue state from a JSON file, replacing the current contents."""
        with open(filename, 'r', encoding='utf-8') as f:
            items = json.load(f)

        self._queue = queue.Queue()
        for item in items:
            self._queue.put(item)
