// In this exercise, you are tasked with writing a JavaScript function named subarraySum.
// This function should take in an array of integers (nums) and another integer (target).
// Your goal is to find a contiguous subarray whose elements sum up to the given target integer.
// The function should return an array containing the starting and ending indices of the subarray.
// If no such subarray exists, return an empty array.

// Examples:
// subarraySum([1, 4, 20, 3, 10, 5], 33) should return [2, 4] because the subarray from index 2 to index 4 sums to 33.
// subarraySum([1, 2, 3], 3) should return [0, 1] because the subarray from index 0 to index 1 sums to 3.

// For this exercise, you can make use of two types of hash tables:
// Map: This is a built-in object in JavaScript designed to store key-value pairs.
// Object: This is another JavaScript data structure that can function as a hash table for storing key-value pairs.

const Result = { PASS: "[92mPASS[0m", FAIL: "[91mFAIL[0m" };

class SubarraySumRecord {
  constructor(nums, target, expected) {
    this.nums = nums;
    this.target = target;
    this.expected = expected;
  }
}

class Solution {
  /**
   * @param {number[]} nums
   * @param {number} target
   * @return {number[]}
   */
  subarraySum(nums, target) {
    const sumIndex = new Map();
    sumIndex.set(0, -1);
    let currentSum = 0;

    for (let i = 0; i < nums.length; i++) {
      currentSum += nums[i];
      // target = num0 + num1 + num2 ... - numN
      // numN = num0 + num1 + num2 - target
      if (sumIndex.has(currentSum - target)) {
        return [sumIndex.get(currentSum - target) + 1, i];
      }
      sumIndex.set(currentSum, i);
    }
    return [];
  }
}

function testSolution(record) {
  const solution = new Solution();
  const result = solution.subarraySum([...record.nums], record.target);
  const pass = JSON.stringify(result) === JSON.stringify(record.expected);

  console.log(`Input: nums = ${JSON.stringify(record.nums)}, target = ${record.target}`);
  console.log(`Expected: ${JSON.stringify(record.expected)}`);
  console.log(`Result: ${JSON.stringify(result)}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new SubarraySumRecord([1, 4, 20, 3, 10, 5], 33, [2, 4]),
  new SubarraySumRecord([1, 2, 3], 3, [0, 1]),
  new SubarraySumRecord([1, -1, 5, -2, 3], 3, [2, 3]),
  new SubarraySumRecord([1, 2, 3], 7, []),
  new SubarraySumRecord([], 0, []),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});

// subarraySum([1, 4, 20, 3, 10, 5], 33) should return [2, 4] because the subarray from index 2 to index 4 sums to 33.
// index    num     currentSum   currentSum - target
// 0         1         1               -32
// 1         4         5               -28
// 2         20        25              -8
// 3         3         28              -5
// 4         10        38               5
// 5         5         43               10

// subarraySum([1, 2, 3], 3) should return [0, 1] because the subarray from index 0 to index 1 sums to 3.
// index    num     currentSum   currentSum - target
// 0         1         1               -2
// 1         2         3                0
// 2         3         6                3
