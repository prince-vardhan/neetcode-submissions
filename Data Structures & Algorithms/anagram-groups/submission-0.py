class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = defaultdict(list)
        for i in strs:
            count = [0]*26
            for s in i:
                count[ord(s)-ord("a")]+=1
            anagram_map[tuple(count)].append(i)
        return list(anagram_map.values())
