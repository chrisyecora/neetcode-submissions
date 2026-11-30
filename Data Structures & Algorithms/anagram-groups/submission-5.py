class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)

        # loop through input list
        # for each, sort word and use as key (homogenizes), use actual word
        # as val
        for s in strs:
            key = str(sorted(s))
            d[key].append(s)
        

        # loop through dict, add sublists to ans list
        ans = []
        for key, sublist in d.items():
            ans.append(sublist)

        return ans