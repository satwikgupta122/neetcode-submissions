class Solution:

    def encode(self, strs: List[str]) -> str:
        s=""
        for i in strs:
            s+=i
            s+=".."
        return s

    def decode(self, s: str) -> List[str]:
        if len(s)==0:
            return []
        l=[]
        k=""
        start=0
        i=0
        while i <len(s):
            if s[i:i+2]=="..":
                k+=s[start:i]
                start=i+2
                i+=2
                l.append(k)
                k=""
            else:
                i+=1
        return l

            

