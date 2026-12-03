class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramDictionary = defaultdict(list)
        base = ord('a')

        for str in strs:
            frequencyList = [0] * 26

            for letter in str:
                letterIndex = ord(letter) - base
                frequencyList[letterIndex] += 1
            
            key = tuple(frequencyList)
            
            anagramDictionary[key].append(str)
        
        return list(anagramDictionary.values())