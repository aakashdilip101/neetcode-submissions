class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter()

        for n in nums:
            c[n] += 1
        
        output = []
        count = 0
        for key, _ in c.most_common():
            count += 1
            output.append(key)

            if count == k:
                break 
        
        return output