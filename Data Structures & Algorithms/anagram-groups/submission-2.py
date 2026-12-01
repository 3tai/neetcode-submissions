class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = defaultdict(list)

        for word in strs:
            countList = [0] * 26
            for char in word: countList[ord(char) - ord('a')] +=1
            freqList = tuple(countList)
            map[freqList].append(word)
        
        groups = list(map.values())
        return groups