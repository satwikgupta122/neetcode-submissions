class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        l=[]
        for j in range (k):
            max=0
            me=-1
            for i in d:
                if d[i]>max:
                    max=d[i]
                    me=i
            l.append(me)
            del d[me]
        return l
        


