class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        curr_set = []
        self.backtracking(0,nums,curr_set,res)
        return res

    def backtracking(self,i,nums,curr_set,res):
        if i == len(nums):
            res.append(curr_set.copy())
            return 
        
        # Decision 1: Include the num[i]
        curr_set.append(nums[i])
        self.backtracking(i+1,nums,curr_set,res)
        curr_set.pop()

        # Decision 2: Exclude the num[i]
        self.backtracking(i+1,nums,curr_set,res)
        

        