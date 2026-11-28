class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.node_map = {}
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key in self.node_map:
            # we used it move it to end
            # maybe just use add and remove here 
            self.remove(key)
            self.add(key)
            return self.node_map[key].value

        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.node_map:
            # update the key
            # use add and remove
            self.node_map[key].value = value
            self.remove(key)
            self.add(key)
            return

        new_node = Node(key, value)
        self.node_map[key] = new_node
        # use add
        self.add(key)

        if len(self.node_map) > self.capacity:
            # just remove front
            lru = self.head.next.key
            self.remove(lru)
            del self.node_map[lru]


    def add(self, key):
        # we need to update the two before and after
        prev = self.tail.prev
        self.tail.prev = self.node_map[key]
        self.node_map[key].next = self.tail
        prev.next = self.node_map[key]
        self.node_map[key].prev = prev

        
    def remove(self, key):
        # just skip in chain
        self.node_map[key].prev.next = self.node_map[key].next
        self.node_map[key].next.prev = self.node_map[key].prev
