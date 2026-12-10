import heapq
class MedianFinder:

    # OPTIMIZED BY MAX AND MIN HEAP
    '''
        we will half the array in 2 parts
            left part will be stored in max heap and right part will be stored in min heap
    '''
    def __init__(self):
        self.max_heap = []
        self.min_heap = []
    
    def addNum(self, num: int) -> None:
        if not self.max_heap:
            heapq.heappush(self.max_heap,-num)
        elif num <= -self.max_heap[0]:
            heapq.heappush(self.max_heap,-num)
        else:
            heapq.heappush(self.min_heap,num)
        # Rebalancing
        if len(self.max_heap) > len(self.min_heap)+1:
            # max heap is too large than min heap
            # pop from max_heap and put in min heap
            heapq.heappush(self.min_heap,-heapq.heappop(self.max_heap))
        elif len(self.min_heap) > len(self.max_heap):
            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))


        
    
    def findMedian(self) -> float:
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        else:
            left = -self.max_heap[0]
            right = self.min_heap[0]
            return (left+right)/2
            
    '''
    BRUTE FORCE
    def __init__(self):
        self.arr = []

    def addNum(self, num: int) -> None: # O(1)
        self.arr.append(num)

    def findMedian(self) -> float: # O(nlogn)
        self.arr.sort()
        length = len(self.arr)

        if length % 2 != 0:
            return self.arr[length // 2]
        else:
            left = length // 2 - 1
            right = length // 2
            return (self.arr[left] + self.arr[right]) / 2
    '''