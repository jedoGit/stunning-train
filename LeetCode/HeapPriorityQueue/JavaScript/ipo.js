// Suppose LeetCode will start its IPO soon. In order to sell a good price of its shares to Venture Capital, LeetCode would like to work on some projects to increase its capital before the IPO. Since it has limited resources, it can only finish at most k distinct projects before the IPO. Help LeetCode design the best way to maximize its total capital after finishing at most k distinct projects.

// You are given n projects where the ith project has a pure profit profits[i] and a minimum capital of capital[i] is needed to start it.

// Initially, you have w capital. When you finish a project, you will obtain its pure profit and the profit will be added to your total capital.

// Pick a list of at most k distinct projects from given projects to maximize your final capital, and return the final maximized capital.

// The answer is guaranteed to fit in a 32-bit signed integer.

// Example 1:

// Input: k = 2, w = 0, profits = [1,2,3], capital = [0,1,1]
// Output: 4
// Explanation: Since your initial capital is 0, you can only start the project indexed 0.
// After finishing it you will obtain profit 1 and your capital becomes 1.
// With capital 1, you can either start the project indexed 1 or the project indexed 2.
// Since you can choose at most 2 projects, you need to finish the project indexed 2 to get the maximum capital.
// Therefore, output the final maximized capital, which is 0 + 1 + 3 = 4.
// Example 2:

// Input: k = 3, w = 0, profits = [1,2,3], capital = [0,1,2]
// Output: 6

// Constraints:

// 1 <= k <= 105
// 0 <= w <= 109
// n == profits.length
// n == capital.length
// 1 <= n <= 105
// 0 <= profits[i] <= 104
// 0 <= capital[i] <= 109

// Time complexity:
// O(NLogN+KLogN)

// Space complexity:
// O(N)

const Result = { PASS: "\x1b[92mPASS\x1b[0m", FAIL: "\x1b[91mFAIL\x1b[0m" };

// Minimal local stand-in for the datastructures-js MaxPriorityQueue that LeetCode
// preloads (https://github.com/datastructures-js/priority-queue).
// dequeue() returns the raw value, matching how the solution below uses it.
class MaxPriorityQueue {
  constructor() {
    this.heap = [];
  }

  size() {
    return this.heap.length;
  }

  isEmpty() {
    return this.heap.length === 0;
  }

  enqueue(value) {
    const heap = this.heap;
    heap.push(value);
    let i = heap.length - 1;
    while (i > 0) {
      const parent = (i - 1) >> 1;
      if (heap[parent] >= heap[i]) break;
      [heap[parent], heap[i]] = [heap[i], heap[parent]];
      i = parent;
    }
    return this;
  }

  dequeue() {
    const heap = this.heap;
    if (!heap.length) return null;
    const top = heap[0];
    const last = heap.pop();
    if (heap.length) {
      heap[0] = last;
      let i = 0;
      while (true) {
        const left = 2 * i + 1;
        const right = left + 1;
        let best = i;
        if (left < heap.length && heap[left] > heap[best]) best = left;
        if (right < heap.length && heap[right] > heap[best]) best = right;
        if (best === i) break;
        [heap[best], heap[i]] = [heap[i], heap[best]];
        i = best;
      }
    }
    return top;
  }
}

class IpoRecord {
  constructor(k, w, profits, capital, expected) {
    this.k = k;
    this.w = w;
    this.profits = profits;
    this.capital = capital;
    this.expected = expected;
  }
}

class Solution {
  /**
   * @param {number} k
   * @param {number} w
   * @param {number[]} profits
   * @param {number[]} capital
   * @return {number}
   */
  findMaximizedCapital(k, w, profits, capital) {
    const n = profits.length;
    const projects = [];

    for (let i = 0; i < n; i++) {
      projects.push([capital[i], profits[i]]);
    }

    projects.sort((a, b) => a[0] - b[0]);

    const maxHeap = new MaxPriorityQueue(); // e.g. from '@datastructures-js/priority-queue'
    let i = 0;

    while (k-- > 0) {
      while (i < n && projects[i][0] <= w) {
        maxHeap.enqueue(projects[i][1]);
        i++;
      }
      if (maxHeap.isEmpty()) {
        return w;
      }

      w += maxHeap.dequeue();
    }

    return w;
  }
}

function testSolution(record) {
  const solution = new Solution();
  const result = solution.findMaximizedCapital(
    record.k,
    record.w,
    [...record.profits],
    [...record.capital]
  );
  const pass = result === record.expected;

  console.log(
    `Input: k = ${record.k}, w = ${record.w}, profits = ${JSON.stringify(record.profits)}, capital = ${JSON.stringify(record.capital)}`
  );
  console.log(`Expected: ${record.expected}`);
  console.log(`Result: ${result}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new IpoRecord(2, 0, [1, 2, 3], [0, 1, 1], 4),
  new IpoRecord(3, 0, [1, 2, 3], [0, 1, 2], 6),
  new IpoRecord(1, 0, [1, 2, 3], [1, 1, 2], 0),
  new IpoRecord(10, 5, [4, 2, 7], [10, 0, 3], 18),
  new IpoRecord(1, 2, [1, 2, 3], [1, 1, 2], 5),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
