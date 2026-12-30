class LRUCache:

    class Node:
        def __init__(self,key: int,value: int):
            self.key = key
            self.value = value
            self.next = None
            self.prev = None

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.Map = {}
        
        self.head = self.Node(-1,-1)
        self.tail = self.Node(-1,-1)
        self.head.next = self.tail
        self.tail.prev = self.head
        
    def get(self, key: int) -> int:
        if key in self.Map:
            node = self.Map[key]
            self.removeNode(node)
            self.addNode(node)
            return node.value
        else:
            return -1



    def put(self, key: int, value: int) -> None:
        if key in self.Map:
            # we need to remove the key from the Map and linkedlist
            Node = self.Map[key]
            Node.value = value
            self.removeNode(Node)
            self.addNode(Node)
            return 
        # Add Node infront of head
        Node = self.Node(key,value)
        self.addNode(Node)
        # we need to store this in hashmap
        self.Map[key] = Node
        if len(self.Map) > self.capacity:
            lru = self.tail.prev
            self.removeNode(lru)
            del self.Map[lru.key]

    def addNode(self,Newnode: Node):
        # adding the node after Head
        # Head <--> old(Node) <--> Tail
        # Head <--> Newnode <--> old(Node) <--> Tail
        oldNode = self.head.next
        self.head.next = Newnode
        Newnode.next = oldNode
        oldNode.prev = Newnode
        Newnode.prev = self.head
    
    def removeNode(self,node : Node):
        # when the limit is reached we need to remove the Last Node in the Linked List
        # Head <--> Node <----> Tail
        prevNode = node.prev
        nextNode = node.next
        prevNode.next = nextNode
        nextNode.prev = prevNode



        


        



