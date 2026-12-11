class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers)-1
        while l<r:
            curr_sum = numbers[l] + numbers[r]
            if curr_sum == target:
                return [l + 1, r + 1]
            elif curr_sum < target:
                l+=1
            else:
                r-=1
        '''
        Brute Force :
            we take all the numbers one by one and Add
                like 2 for loop 
        ** list is sorted
        what else we can do:
            we can go through the list just once:
                then we can have a pointer:
                    a left pointer 
                    a right pointer 
                    if left + right == target :
                        return [left,right]
                    elif:
                        left + right < target
                            left += 1
                    else:
                        right += 1
        '''


        