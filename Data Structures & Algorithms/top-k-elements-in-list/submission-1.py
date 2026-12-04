class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency={}
        for num in nums:
            if num in frequency:
                frequency[num]+=1
            else:
                frequency[num]=1
            
        list_ans=sorted(frequency.items(),key=lambda x:x[1],reverse=True)

        result=[item[0] for item in list_ans[:k]]

        return result
        