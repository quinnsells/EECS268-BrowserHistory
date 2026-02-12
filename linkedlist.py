from node import Node

class LinkedList:
    
    def __init__(self):
        self.head = None
        self._length = 0
    
    def length(self):
        return self._length
    
    def insert(self, index, entry):
        if index < 0 or index > self._length:
            raise RuntimeError("Index out of bounds")
        
        new_node = Node(entry)
    
        if index == 0:
            new_node.next = self.head
            self.head = new_node
        else:
            current = self.head
            for _ in range(index - 1):
                current = current.next
            
            new_node.next = current.next
            current.next = new_node
        
        self._length += 1
    
    def remove(self, index):

        if index < 0 or index >= self._length:
            raise RuntimeError("Index out of bounds")
        
        if index == 0:
            removed_node = self.head
            self.head = self.head.next
        else:
            current = self.head
            for _ in range(index - 1):
                current = current.next
            
            removed_node = current.next
            current.next = removed_node.next
        
        self._length -= 1
        return removed_node.data
    
    def get(self, index):
        if index < 0 or index >= self._length:
            raise RuntimeError("Index out of bounds")
        
        current = self.head
        for _ in range(index):
            current = current.next
        
        return current.data
    
    def set(self, index, entry):
        if index < 0 or index >= self._length:
            raise RuntimeError("Index out of bounds")
        
        current = self.head
        for _ in range(index):
            current = current.next
        
        current.data = entry
    
    def clear(self):
        self.head = None
        self._length = 0

