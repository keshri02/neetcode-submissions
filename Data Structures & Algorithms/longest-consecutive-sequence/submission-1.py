class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen=set(nums)
        max_count=0
        for num in seen:
            if num - 1 not in seen:
                start=num
                count=1
                while start+1 in seen:
                    start+=1
                    count+=1
                max_count=max(max_count,count)
        return max_count
            

           