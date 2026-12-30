class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        word_list = s.split(" ")

        if len(pattern) != len(word_list):
            return False

        if len(set(pattern)) != len(set(word_list)):
            return False

        # "abba", s = "dog cat dog cat" zip => (a, dog), (b, cat), (b, dog), (a, cat) > set() => (a, dog), (b, cat), (b, dog), (a, cat) => length == 4
        if len(set(zip(pattern, word_list))) != len(set(pattern)):
            return False

        return True
        

        
class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s_list = s.split(" ")
        
        if len(pattern) != len(s_list):
            return False

        letter_to_word_map = {}
        word_to_letter_map = {}

        for i in range(len(pattern)):
           letter = pattern[i]
           word = s_list[i]

           if letter in letter_to_word_map and letter_to_word_map.get(letter) != word:
               return False
           if word in word_to_letter_map and word_to_letter_map.get(word) != letter:
               return False

           letter_to_word_map[letter] = word
           word_to_letter_map[word] = letter

        return True