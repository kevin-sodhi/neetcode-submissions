class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        '''
        We need to choose the task that has the highest freq first
        so it will bo done the cooltime and we will have to use less idle
        '''
        tasks = Counter(tasks) # we got the freq of each task
        heap = list(tasks.values()) # we converted the freq in the list
        # now we can use max_heap to get the the max values
        heapq.heapify_max(heap)
        time = 0
        queue = deque()
        while heap or queue:
            time += 1
            if heap:
                count = heapq.heappop_max(heap)
                count -= 1
                if count > 0:
                    queue.append([count,time+n])
            
            if queue and queue[0][1] == time:
                count,ready_time = queue.popleft()
                heapq.heappush_max(heap,count)
            
        return time




        