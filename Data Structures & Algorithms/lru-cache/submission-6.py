class DLL:
    def __init__(self, key = -1, val = -1):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.shelf = dict()
        self.oldest = DLL()
        self.latest = DLL()
        self.oldest.next, self.latest.prev = self.latest, self.oldest

    def get(self, key: int) -> int:
        res = self.shelf.get(key)
        if res == None: return -1
        # otherwise move key to from of stack
        self.keyToFront(key)
        return res.val

    def put(self, key: int, value: int) -> None:
        # update elem if already in dict
        if self.shelf.get(key) != None:
            self.updateVal(key, value)
            self.keyToFront(key)
        # num of new dict elem less than capacity
        elif len(self.shelf) < self.capacity:
            self.addNode(key, value)
        else: # dict at capacity
            # evict first elem
            self.shelf.pop(self.oldest.next.key) # remove first stack key from dict
            self.oldest.next = self.oldest.next.next
            self.oldest.next.prev = self.oldest

            # add the new dict elem and new key to stack
            self.addNode(key, value)

    def keyToFront(self, key):
        temp = self.shelf.get(key)
        temp.prev.next = temp.next
        temp.next.prev = temp.prev
        temp.prev = self.latest.prev
        temp.next = self.latest
        self.latest.prev = temp
        temp.prev.next = temp

    def updateVal(self, key, val):
        temp = self.shelf.get(key)
        temp.val = val
    
    def addNode(self, key, val):
        newNode = DLL(key, val)
        newNode.prev = self.latest.prev
        newNode.next = self.latest
        self.latest.prev = newNode
        newNode.prev.next = newNode
        self.shelf[key] = newNode