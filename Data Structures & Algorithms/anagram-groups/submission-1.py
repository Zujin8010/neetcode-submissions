class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for s in strs:
        #sorted(s) will return char list like ['a','b','c']
            key = "".join(sorted(s))
            groups[key].append(s)

        return list(groups.values())



