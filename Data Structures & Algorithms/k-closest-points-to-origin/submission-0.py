import math
import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        '''
        Euclidean distance (sqrt((x1 - x2)^2 + (y1 - y2)^2))
        we need to find k num of points that are closer to (0,0)
        [[x1,y1],
         [x2,y2]]
        are they asking which point is closer between the given points ?
            yes
        
        algo:
            go through each point and calculate the distance from origin
            we would need to compare the points for comparison we can use min_heap
            after calculation put the points in min_heap
            then remove k number of pop from the heap and return in res
            return in list 
        '''
        res = []
        heap = []
        for x,y in points:
            Edistance = math.sqrt((x-0)**2 + (y-0)**2)
            ## ques: how do we get the points when we pop from heap ?
            heapq.heappush(heap,(Edistance,x,y))
        
        for _ in range(k):
            distance, x, y = heapq.heappop(heap)
            res.append([x,y])
        return res



        