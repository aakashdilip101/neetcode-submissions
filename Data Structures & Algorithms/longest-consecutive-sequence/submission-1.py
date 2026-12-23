class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set()

        for n in nums:
            s.add(n)
        
        starters = []
        for n in nums:
            if not n - 1 in s:
                starters.append(n)

        max_length = 0
        for n in starters:
            cur_length = 1
            while n + 1 in s:
                cur_length += 1
                n += 1
            
            max_length = max(cur_length, max_length)
        
        return max_length
            