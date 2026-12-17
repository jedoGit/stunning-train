// In this exercise, your task is to write a JavaScript function named groupAnagrams.
// The function will take an array of strings as its parameter.Your goal is to group
// anagrams from the given list of strings.An anagram is a word or phrase that forms a different word or phrase when the letters are rearranged.
// Your function should return an array of arrays, where each inner array contains a group of anagram strings.

// Examples:
// groupAnagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']) should return [ ['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat'] ].
// groupAnagrams(['abc', 'cab', 'bca', 'xyz', 'zyx']) should return [ ['abc', 'cab', 'bca'], ['xyz', 'zyx'] ].

// You can solve this problem using either of the two types of hash tables available in JavaScript:
// Map: A built-in object that lets you store key-value pairs in an organized manner.
// Object: A fundamental data structure in JavaScript that can also be used as a hash table for storing key-value pairs.

const Result = { PASS: "\x1b[92mPASS\x1b[0m", FAIL: "\x1b[91mFAIL\x1b[0m" };

class GroupAnagramsRecord {
  constructor(arrStr, expected) {
    this.arrStr = arrStr;
    this.expected = expected;
  }
}

class Solution {
  /**
   * @param {string[]} arrStr
   * @return {string[][]}
   */
  groupAnagrams(arrStr) {
    const anagramMap = new Map();

    // We want to loop through each string in the input array and sort each string.
    // After sorting, we want to check the Map if the sorted string exist,
    // if not, add the data => key: sorted string, value: array of the strings
    // if exists, push the str to the value field of the key.
    for (const str of arrStr) {
      const chars = Array.from(str);
      chars.sort();
      const sortedStr = chars.join("");

      anagramMap.has(sortedStr)
        ? anagramMap.get(sortedStr).push(str)
        : anagramMap.set(sortedStr, [str]);

      // if (anagramMap.has(sortedStr)) {
      //   anagramMap.get(sortedStr).push(str);
      // } else {
      //   // Create an array, add array to map
      //   const strGrp = [str];
      //   anagramMap.set(sortedStr, strGrp);
      // }
    }

    // Return the map values as array of arrays

    return Array.from(anagramMap.values());
  }
}

function testSolution(record) {
  const solution = new Solution();
  const result = solution.groupAnagrams([...record.arrStr]);
  const pass = JSON.stringify(result) === JSON.stringify(record.expected);

  console.log(`Input: arrStr = ${JSON.stringify(record.arrStr)}`);
  console.log(`Expected: ${JSON.stringify(record.expected)}`);
  console.log(`Result: ${JSON.stringify(result)}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new GroupAnagramsRecord(
    ["eat", "tea", "tan", "ate", "nat", "bat"],
    [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
  ),
  new GroupAnagramsRecord(
    ["abc", "cab", "bca", "xyz", "zyx"],
    [["abc", "cab", "bca"], ["xyz", "zyx"]]
  ),
  new GroupAnagramsRecord([], []),
  new GroupAnagramsRecord([""], [[""]]),
  new GroupAnagramsRecord(["a"], [["a"]]),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
