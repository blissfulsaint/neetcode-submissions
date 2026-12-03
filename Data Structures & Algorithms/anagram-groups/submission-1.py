class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramDictionary = {}

        for str in strs:
            frequencyList = [0] * 26

            for letter in str:
                letterIndex = ord(letter) - ord('a')
                frequencyList[letterIndex] += 1
            
            key = tuple(frequencyList)
            
            if key in anagramDictionary:
                anagramDictionary[key].append(str)
            else:
                anagramDictionary[key] = [str]
        
        return list(anagramDictionary.values())