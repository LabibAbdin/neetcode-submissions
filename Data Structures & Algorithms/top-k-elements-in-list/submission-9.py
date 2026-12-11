class Solution:
       
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        top_fr=[]
        seen={}
        for num in nums:
            if num in seen:
                seen[num]=seen[num]+1
            else:
                seen[num]=1
        for num,frq in Counter(seen).most_common(k):
            top_fr.append(num)
        return top_fr
    
   
    
        
            
        
        
        
            