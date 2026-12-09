class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l=[]
        
        c=0
        pn0=1
        for i in nums:
            if i !=0:
                pn0*=i
            else:
                c+=1
        if 0 not in nums:
            for i in nums:
                l.append(pn0//i)
        else:
            for i in nums:
                if i!=0:
                    l.append(0)
                else:
                    if c==1:
                        l.append(pn0)
                    else:
                        l.append(0)
                

        return l
            
        