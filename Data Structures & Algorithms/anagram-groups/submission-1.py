class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count_dictionary = {}
        for word in strs:
            count = [0]*26
            for char in word:
                count[ord(char) - ord('a')] += 1
            count = tuple(count)    
            if count not in count_dictionary:
                count_dictionary[count] = []
            count_dictionary[count].append(word)
        return list(count_dictionary.values())    
        