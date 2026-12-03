import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # using min_heap
        heap = []
        for num in nums:
            heapq.heappush(heap,num)
            if len(heap)>k:
                heapq.heappop(heap)
        return heap[0]

    
        # now we have to find kth largest element
        '''
        using max_heap
        heapq.heapify_max(nums)
        for i in range(k):
            num = heapq.heappop_max(nums)
        return num
        '''


            
        
        