class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        curr_set = []
        nums.sort()
        self.backtracking(0,nums,curr_set,res)
        return res
    

    def backtracking(self,i,nums,curr_set,res):
        if i == len(nums):
            res.append(curr_set.copy())
            return
        
        # Including 
        curr_set.append(nums[i])
        self.backtracking(i+1,nums,curr_set,res)
        curr_set.pop()

        # excluding (we need to prevent the genration of dupes)
        while i+1 < len(nums) and nums[i] == nums[i+1]:
            i+=1
        self.backtracking(i+1,nums,curr_set,res)
                
