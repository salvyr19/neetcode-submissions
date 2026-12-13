class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        r  = max(piles)
        l = 1
        
        while l < r :
            m = (l+r)//2
            h_p = h
            for p in piles : 
                if p%m == 0 : 
                    h_p  -= p//m
                else  :
                    h_p -= (1 + p//m)

            if h_p < 0 :
                l = m + 1
            else  : 
                r = m
        return l


     