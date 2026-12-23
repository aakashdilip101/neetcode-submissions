class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hm = defaultdict(list)
        for s in strs:
            s_sort = "".join(sorted(s))
            hm[s_sort].append(s)
        
        output = []
        for v in hm.values():
            output.append(v)

        return output
        