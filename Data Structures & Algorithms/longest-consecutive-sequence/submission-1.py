class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen=set(nums)
        longest=0

        for num in seen:
            if (num-1) in seen:
                continue 
            current_num=num
            count=1

            while current_num+1 in seen:
                current_num+=1
                count+=1

            longest=max(longest,count) 
        return longest