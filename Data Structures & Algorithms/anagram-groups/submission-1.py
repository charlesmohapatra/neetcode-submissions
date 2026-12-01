class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = defaultdict(list)
        for str1 in strs:
            count = [0] * 26
            for c in str1:
                count[ord(c) - ord('a')] += 1
            hash_map[tuple(count)].append(str1)
        return list(hash_map.values())