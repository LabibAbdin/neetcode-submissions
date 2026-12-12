class Solution:

    def encode(self, strs: List[str]) -> str:
        word= ""
        for words in strs:
            count=len(words)
            word+=str(count)+"#"+words
        return word
        


    def decode(self, s: str) -> List[str]:
        lis=[]
        i=0
        while i < len(s):
            j=i
            while s[j]!="#":
                j+=1
            length=int(s[i:j])
            lis.append(s[j+1:j+1+length])
            i=j+1+length
        return lis
                
           
    
                

