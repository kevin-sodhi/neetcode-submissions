class MedianFinder:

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
        