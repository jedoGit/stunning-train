// TC: O(n^n) There's two nested for loops
// SC: O(1) Does not create new memory

const Result = { PASS: "\x1b[92mPASS\x1b[0m", FAIL: "\x1b[91mFAIL\x1b[0m" };

class BubbleSortRecord {
  constructor(array, expected) {
    this.array = array;
    this.expected = expected;
  }
}

class Solution {
  /**
   * @param {number[]} array
   * @return {number[]}
   */
  bubbleSort(array) {
    for (let i = array.length - 1; i > 0; i--) {
      for (let j = 0; j < i; j++) {
        if (array[j] > array[j + 1]) {
          let temp = array[j];
          array[j] = array[j + 1];
          array[j + 1] = temp;
        }
      }
    }

    return array;
  }
}

function testSolution(record) {
  const solution = new Solution();
  // clone the input because the sort is done in place
  const result = solution.bubbleSort([...record.array]);
  const pass = JSON.stringify(result) === JSON.stringify(record.expected);

  console.log(`Input: array = ${JSON.stringify(record.array)}`);
  console.log(`Expected: ${JSON.stringify(record.expected)}`);
  console.log(`Result: ${JSON.stringify(result)}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new BubbleSortRecord([4, 2, 6, 5, 1, 3], [1, 2, 3, 4, 5, 6]),
  new BubbleSortRecord([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
  new BubbleSortRecord([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
  new BubbleSortRecord([3, 1, 3, 2, 1], [1, 1, 2, 3, 3]),
  new BubbleSortRecord([-2, 7, 0, -5, 3], [-5, -2, 0, 3, 7]),
  new BubbleSortRecord([1], [1]),
  new BubbleSortRecord([], []),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
