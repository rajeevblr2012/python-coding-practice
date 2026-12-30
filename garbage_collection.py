import gc
import sys


class Node:
    def __init__(self, name):
        self.name = name
        self.next = None


# Create a circular linked list to demonstrate garbage collection
node1 = Node("Node 1")
node2 = Node("Node 2")
print(f"Initial references to node1: {sys.getrefcount(node1)}")
print(f"Initial references to node2: {sys.getrefcount(node2)}")
# Create a circular reference
node1.next = node2
node2.next = node1  # Creates a circular reference
print("Circular reference created between node1 and node2.")
print(f"References to node1 after circular reference: {sys.getrefcount(node1)}")
print(f"References to node2 after circular reference: {sys.getrefcount(node2)}")

# Remove references to the nodes
# node1 = None
# node2 = None
del node1
del node2
# print(f"References to node1 after setting to None: {sys.getrefcount(node1)}")
# print(f"References to node2 after setting to None: {sys.getrefcount(node2)}")

# Force garbage collection
collected = gc.collect()
print(f"Garbage collector: collected {collected} objects.")
