class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = {}
        for i in range(len(nums)):
            h[nums[i]] = i
        print(h)
        for i in range(len(nums)):
            n = (target - nums[i])
            print(n)
            if n in h:
                if i==h[n]:
                    continue
                else:
                    return [i,h[n]]
                
        
            
        