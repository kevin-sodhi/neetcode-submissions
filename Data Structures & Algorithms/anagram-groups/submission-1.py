class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''
        anagram is no of freq in the chr
        '''
        maps = defaultdict(list)
        for s in strs:
            count = [0]*26
            for ch in s:
                count[ord(ch)-ord('a')] += 1
            key = tuple(count)
            maps[key].append(s)
        return list(maps.values())



        
        