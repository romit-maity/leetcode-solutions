"""
PROBLEM: Group Anagrams
SOURCE: LeetCode #49
DIFFICULTY: Medium
DATE: 02-02-2026

--- LOGIC/PATTERN ---
Categorization via Hashing: Anagrams are identical when sorted alphabetically

--- COMPLEXITY ---
Time: O(n logn) - sorted() uses TimSort, which has a TC of O(n logn)
Space: O(n) - In the worst case, we store every word as an unique anagram

or, if k (no. of characters in word) is not a small, fixed constant,
Time: O(n.k log k)
Space: O(n.k)
"""

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        groups = dict()

        for word in strs:
            # base form of word = alphabetically rearranged letters in word
            # so basically, a group ID
            base = "".join(sorted(word))

            # If base already exists, word is an anagram
            if base in groups:
                groups[base].append(word)
            
            # If new anagram, initialize a new group
            else:
                groups[base] = [word]

        return [grp for grp in groups.values()]
    
""""
Another (Better but more complex approach)

--- LOGIC/PATTERN ---
Using a fixed-size array or a tuple of counts as a hash key

--- COMPLEXITY ---
Time: O(n.k) - We replace the TimSort with an ID Tuple, k being no. of characters in word
Space: O(n.k) - In the worst case, we store every word as an unique anagram
"""

def groupAnagrams(strs):
    groups = dict()

    for word in strs:
        # 1. Create a frequency array of size 26 (a-z)
        # All counts start at 0
        base = [0] * 26
        
        for char in word:
            # 2. Map 'a' -> 0, 'b' -> 1, etc.
            # ord('a') is 97, so ord('b') - 97 = 1
            index = ord(char) - ord('a')
            base[index] += 1
        
        # 3. Convert list to tuple to use as a dictionary key
        # lists are not hashable (can't be keys)
        key = tuple(base)

        # 4. Initialize new anagrams
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    
    return list(groups.values())