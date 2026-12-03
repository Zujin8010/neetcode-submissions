class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for s in strs:
        #sorted(s) will return char list like ['a','b','c']
            key = "".join(sorted(s))
            groups[key].append(s)

        return list(groups.values())



# class Solution:
#     def groupAnagrams(self, strs:list[str]) -> list[list[str]]:
#         groups = defaultdict(list)

#         for s in strs:
#             count = [0]*26
#             for c in s :
#                 count[ord(c)-ord("a")] +=1
            
#             groups[tuple(count)].apend(s)
#         return list(group.values())