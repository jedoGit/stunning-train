// In this exercise, you are tasked with writing a JavaScript function called twoSum.
// The function should accept an array of integers(nums) and an integer(target).
// Your task is to find two numbers in the array that sum up to the target integer.
// The function should return an array containing the indices of these two numbers.
// If no such numbers exist, return an empty array.

// Examples:
// twoSum([2, 7, 11, 15], 9) should return [0, 1] because nums[0] + nums[1] = 2 + 7 = 9.
// twoSum([3, 2, 4], 6) should return [1, 2] because nums[1] + nums[2] = 2 + 4 = 6.

// There are two primary types of hash tables you can use for this exercise:
// Map: A built-in object in JavaScript that allows you to store key-value pairs.
// Object: Another built-in data structure in JavaScript can also be used as a hash table to store key-value pairs.

const Result = { PASS: "\x1b[92mPASS\x1b[0m", FAIL: "\x1b[91mFAIL\x1b[0m" };

class TwoSumRecord {
  constructor(nums, target, expected) {
    this.nums = nums;
    this.target = target;
    this.expected = expected;
  }
}

class Solution {
  /**
   * @param {number[]} arrNums
   * @param {number} target
   * @return {number[]}
   */
  twoSumIndexLoop(arrNums, target) {
    const numMap = new Map();

    // We want to iterate through the arrNums and compute this: complement = target - arrNum[i]
    // complement is the number we want to search from the input arrNum: target = complement + arrNum[i]

    for (let i = 0; i < arrNums.length; i++) {
      const num = arrNums[i];
      const complement = target - num;

      // Check if we already have complement in our numMap, if so, return the value, if not add it to numMap
      if (numMap.has(complement)) {
        return [numMap.get(complement), i];
      }

      numMap.set(num, i);
    }

    return [];
  }

  // More Compact solution: TC: O(n), SC: O(nLog(n))
  /**
   * @param {number[]} arrNums
   * @param {number} target
   * @return {number[]}
   */
  twoSum(arrNums, target) {
    const numMap = new Map();

    // Use iterables
    for (let [i, n] of arrNums.entries()) {
      const complement = target - n;

      if (numMap.has(complement)) {
        return [numMap.get(complement), i];
      }

      numMap.set(n, i);
    }

    return [];
  }
}

function testSolution(record) {
  const solution = new Solution();
  const result = solution.twoSum([...record.nums], record.target);
  const resultIndexLoop = solution.twoSumIndexLoop([...record.nums], record.target);
  const expected = JSON.stringify(record.expected);
  const pass = JSON.stringify(result) === expected && JSON.stringify(resultIndexLoop) === expected;

  console.log(`Input: nums = ${JSON.stringify(record.nums)}, target = ${record.target}`);
  console.log(`Expected: ${expected}`);
  console.log(`Result (twoSum): ${JSON.stringify(result)}`);
  console.log(`Result (twoSumIndexLoop): ${JSON.stringify(resultIndexLoop)}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new TwoSumRecord([2, 7, 11, 15], 9, [0, 1]),
  new TwoSumRecord([3, 2, 4], 6, [1, 2]),
  new TwoSumRecord([3, 3], 6, [0, 1]),
  new TwoSumRecord([-1, -2, -3, -4, -5], -8, [2, 4]),
  new TwoSumRecord([1, 2, 3], 7, []),
  new TwoSumRecord([], 0, []),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
