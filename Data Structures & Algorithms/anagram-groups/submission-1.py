class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}
        l=[]
        for i in strs:
            s=""
            for j in i:
                s+=j
            s1=sorted(s)
            s2=""
            for k in s1:
                s2+=k

            if s2 in d:
                d[s2].append(i)
            else:
                d[s2]=[i]
        for i in d:
            l.append(d[i])
        return l
            


                
        