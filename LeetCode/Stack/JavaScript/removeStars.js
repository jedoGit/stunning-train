// You are given a string s, which contains stars *.

// In one operation, you can:

// Choose a star in s.
// Remove the closest non-star character to its left, as well as remove the star itself.
// Return the string after all stars have been removed.

// Note:

// The input will be generated such that the operation is always possible.
// It can be shown that the resulting string will always be unique.

// Example 1:

// Input: s = "leet**cod*e"
// Output: "lecoe"
// Explanation: Performing the removals from left to right:
// - The closest character to the 1st star is 't' in "leet**cod*e". s becomes "lee*cod*e".
// - The closest character to the 2nd star is 'e' in "lee*cod*e". s becomes "lecod*e".
// - The closest character to the 3rd star is 'd' in "lecod*e". s becomes "lecoe".
// There are no more stars, so we return "lecoe".
// Example 2:

// Input: s = "erase*****"
// Output: ""
// Explanation: The entire string is removed, so we return an empty string.

// Constraints:

// 1 <= s.length <= 105
// s consists of lowercase English letters and stars *.
// The operation above can be performed on s.

// TC: O(n) we're looping through an array
// SC: O(n) we're using an array to store the values

const Result = { PASS: "\x1b[92mPASS\x1b[0m", FAIL: "\x1b[91mFAIL\x1b[0m" };

class RemoveStarsRecord {
  constructor(s, expected) {
    this.s = s;
    this.expected = expected;
  }
}

class Solution {
  /**
   * @param {string} s
   * @return {string}
   */
  removeStars(s) {
    // Here we want to use stack
    let myStack = [];

    // We want to check each chars of the string s
    // If it's not "*", we push it to the stack.
    // If it is "*", we pop the last element of the stack.
    for (let i = 0; i < s.length; i++) {
      if (s.at(i) !== "*") {
        myStack.push(s.at(i));
      } else {
        myStack.pop();
      }
    }

    // Need to return a string
    return myStack.join("");
  }
}

function testSolution(record) {
  const solution = new Solution();
  const result = solution.removeStars(record.s);
  const pass = result === record.expected;

  console.log(`Input: s = ${JSON.stringify(record.s)}`);
  console.log(`Expected: ${JSON.stringify(record.expected)}`);
  console.log(`Result: ${JSON.stringify(result)}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new RemoveStarsRecord("leet**cod*e", "lecoe"),
  new RemoveStarsRecord("erase*****", ""),
  new RemoveStarsRecord("abc", "abc"),
  new RemoveStarsRecord("a*b*c", "c"),
  new RemoveStarsRecord("ab**cd*e", "ce"),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
