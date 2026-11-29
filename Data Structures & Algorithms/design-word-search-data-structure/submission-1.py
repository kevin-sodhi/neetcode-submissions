class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.word = True

    def search(self, word: str) -> bool:

        def dfs(j,root):
            curr = root
            for i in range(j,len(word)):
                c = word[i]
                if c == ".":
                    ## when we find the dots
                    # we need to iterate over the word after the dot and check if we have it
                    for child in curr.children.values():
                        if dfs(i+1,child):
                            return True
                    return False
                else:
                    if c not in curr.children:
                        return False
                    curr = curr.children[c]
            return curr.word
        return dfs(0,self.root)

        
        '''
        MY wronge approch
        2 cases
            1. if it has chr then return True
            2. if it has num of dots that are equal to chr then return True
        
        count = 0
        curr = self.root
        for c in word:
            if c not in curr.children:
                if c != ".":
                    return False
                else:
                    count += 1
                    if (len(c) + count) < len(curr.children):
                        return False
                    return True
                    # we need to check how many "." are there if it is less than the chr 
                    # that is already in childern then return false
                    
            return True



            right answer 
                    # we are going to look for the chr in each node 
        def dfs(j,root):
            curr = self.root
            for i in range(len(word)):
                c = word[i]

                if c == ".":
                    # .abc or a.c or ab.
                    # we need to check after the dot
                    for child in curr.children.values(): # child are the nodes 
                        if dfs(i+1,child):
                            return True
                        return False
                else:
                    if c not in curr.children:
                        return False
                    curr = curr.children[c]
            return curr.word
        '''


        
