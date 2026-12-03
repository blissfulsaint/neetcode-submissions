class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        outputArray = []
        anagramDictionary = {}

        for str in strs:
            frequencyList = [0] * 26

            for letter in str:
                letterIndex = ord(letter) - ord('a')
                frequencyList[letterIndex] += 1
            
            key = tuple(frequencyList)
            
            if key in anagramDictionary:
                outputArray[anagramDictionary[key]].append(str)
            else:
                outputArray.append([str])
                anagramDictionary[key] = len(outputArray) - 1
        
        return outputArray