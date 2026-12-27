class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        g={}
        
        for word in strs:
            sort_words="".join(sorted(word))
            if sort_words not in g:
                g[sort_words]=[]

            g[sort_words].append(word)
        return list(g.values())



        