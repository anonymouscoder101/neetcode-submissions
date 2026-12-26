class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Different str lens, so can't be an anagram
        if len(s) != len(t):
            return False
        
        # For all English lowercase letters
        count = [0] * 26 # One spot per lowercase letter; idx = ord(ch) - ord('a')

        # count[i] tracks (occurences in s) - (occurences in t) for letter 'a'+i
        # Tally s (+) against t (-)
        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1 # Count char from s
            count[ord(t[i]) - ord('a')] -= 1 # Cancel w/ char from t
        
        # If any letter has nonzero imbalance, strings aren't anagrams
        for val in count:
            if val != 0:
                return False
        return True