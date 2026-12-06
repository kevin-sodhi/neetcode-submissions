class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''
        Optimized Using Monotonic decreasing stack
            Algo :
                we will loop through the array:
                    while stack and temp[i] > stack[-1]:
                        stack.pop()
                        we will stote the pop element from the stand and update the res array based on the index
                each element will be added in the stack of [temp[i],i]
        '''
        res = [0]*len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[i] > stack[-1][0]:
                temp,idx = stack.pop()
                res[idx] = i - idx
            stack.append([temperatures[i],i])
        return res
        
        
        
        
        
        '''
        res = []
        Brute force : O(n^2)
            we go through all the days and find the warmer day 
            ad we do this for each day 
        
        for i in range(len(temperatures)):
            j = i+1
            while j < len(temperatures):
                if temperatures[j] <= temperatures[i]:
                    j+=1
                    continue
                else:
                    day = j - i
                    res.append(day)
                    break
            if j == len(temperatures):
                res.append(0)
        return res
        '''


            

