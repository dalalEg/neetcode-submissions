class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p)> len(s) :
            return []
        countS,countP=[0]*26,[0]*26
        n=len(p)
        for pp in p :
            countP[ord(pp)-ord('a')]+=1
        res=[]
        l=0
        for i in range(len(s)):
            countS[ord(s[i])-ord('a')]+=1
            if i-l+1==n:
                if countS==countP:
                    res.append(l)
                countS[ord(s[l])-ord('a')]-=1
                l+=1
            
        return res

