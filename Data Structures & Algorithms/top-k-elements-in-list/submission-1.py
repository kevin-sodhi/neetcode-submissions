import heapq     # importing for Heap PQ
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # USING HEAP MIN O(nlogk))
        count = defaultdict(int)
        for i in range(len(nums)):
            count[nums[i]] += 1 
        heap = []
        for num,freq in count.items():
            heapq.heappush(heap,(freq,num))
            if len(heap)>k:
                heapq.heappop(heap)
        return [num for frq,num in heap]
        

        
            
