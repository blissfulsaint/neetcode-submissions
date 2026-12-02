class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countsS = {}
        countsT = {}

        for letter in s:
            countsS[letter] = countsS.get(letter, 0) + 1

        for letter in t:
            countsT[letter] = countsT.get(letter, 0) + 1
        
        return countsS == countsT
