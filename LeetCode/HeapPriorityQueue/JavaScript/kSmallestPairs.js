// You are given two integer arrays nums1 and nums2 sorted in non-decreasing order and an integer k.

// Define a pair (u, v) which consists of one element from the first array and one element from the second array.

// Return the k pairs (u1, v1), (u2, v2), ..., (uk, vk) with the smallest sums.

// Example 1:

// Input: nums1 = [1,7,11], nums2 = [2,4,6], k = 3
// Output: [[1,2],[1,4],[1,6]]
// Explanation: The first 3 pairs are returned from the sequence: [1,2],[1,4],[1,6],[7,2],[7,4],[11,2],[7,6],[11,4],[11,6]
// Example 2:

// Input: nums1 = [1,1,2], nums2 = [1,2,3], k = 2
// Output: [[1,1],[1,1]]
// Explanation: The first 2 pairs are returned from the sequence: [1,1],[1,1],[1,2],[2,1],[1,2],[2,2],[1,3],[1,3],[2,3]

// Constraints:

// 1 <= nums1.length, nums2.length <= 105
// -109 <= nums1[i], nums2[i] <= 109
// nums1 and nums2 both are sorted in non-decreasing order.
// 1 <= k <= 104
// k <= nums1.length * nums2.length

const Result = { PASS: "\x1b[92mPASS\x1b[0m", FAIL: "\x1b[91mFAIL\x1b[0m" };

// Minimal local stand-in for the datastructures-js MinPriorityQueue that LeetCode
// preloads (https://github.com/datastructures-js/priority-queue).
// The constructor takes a priority callback; dequeue() returns the raw value.
class MinPriorityQueue {
  constructor(getPriority = (x) => x) {
    this.getPriority = getPriority;
    this.heap = [];
  }

  size() {
    return this.heap.length;
  }

  isEmpty() {
    return this.heap.length === 0;
  }

  front() {
    return this.heap.length ? this.heap[0] : null;
  }

  enqueue(value) {
    const heap = this.heap;
    heap.push(value);
    let i = heap.length - 1;
    while (i > 0) {
      const parent = (i - 1) >> 1;
      if (this.getPriority(heap[parent]) <= this.getPriority(heap[i])) break;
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
        if (left < heap.length && this.getPriority(heap[left]) < this.getPriority(heap[best])) best = left;
        if (right < heap.length && this.getPriority(heap[right]) < this.getPriority(heap[best])) best = right;
        if (best === i) break;
        [heap[best], heap[i]] = [heap[i], heap[best]];
        i = best;
      }
    }
    return top;
  }
}

class KSmallestPairsRecord {
  constructor(nums1, nums2, k, expected) {
    this.nums1 = nums1;
    this.nums2 = nums2;
    this.k = k;
    this.expected = expected;
  }
}

class Solution {
  /**
   * @param {number[]} nums1
   * @param {number[]} nums2
   * @param {number} k
   * @return {number[][]}
   */
  kSmallestPairs(nums1, nums2, k) {
    let res = [];

    if (!nums1.length || !nums2.length || !k) {
      return res;
    }

    // This is a queue of type X which is a flattened array that looks like [sum,i,j],
    //  we need to prioritize it by sum, which is X[0]
    let hmin = new MinPriorityQueue((X) => X[0]);
    let visited = new Set();

    // push to the heap: [sum(nums1[0], nums2[0]), 0, 0]
    hmin.enqueue([nums1[0] + nums2[0], 0, 0]);
    visited.add(`0,0`);

    while (k && hmin.size()) {
      let [s, i, j] = hmin.dequeue();

      res.push([nums1[i], nums2[j]]);

      if (i + 1 < nums1.length) {
        if (!visited.has(`${i + 1},${j}`)) {
          hmin.enqueue([nums1[i + 1] + nums2[j], i + 1, j]);
          visited.add(`${i + 1},${j}`);
        }
      }

      if (j + 1 < nums2.length) {
        if (!visited.has(`${i},${j + 1}`)) {
          hmin.enqueue([nums1[i] + nums2[j + 1], i, j + 1]);
          visited.add(`${i},${j + 1}`);
        }
      }

      k -= 1;
    }

    return res;
  }
}

// Pairs with equal sums may be returned in any order, so compare order-independently.
function normalizePairs(pairs) {
  return JSON.stringify([...pairs].map((p) => [...p]).sort((a, b) => a[0] - b[0] || a[1] - b[1]));
}

function testSolution(record) {
  const solution = new Solution();
  const result = solution.kSmallestPairs([...record.nums1], [...record.nums2], record.k);
  const pass = normalizePairs(result) === normalizePairs(record.expected);

  console.log(
    `Input: nums1 = ${JSON.stringify(record.nums1)}, nums2 = ${JSON.stringify(record.nums2)}, k = ${record.k}`
  );
  console.log(`Expected: ${JSON.stringify(record.expected)}`);
  console.log(`Result: ${JSON.stringify(result)}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new KSmallestPairsRecord([1, 7, 11], [2, 4, 6], 3, [[1, 2], [1, 4], [1, 6]]),
  new KSmallestPairsRecord([1, 1, 2], [1, 2, 3], 2, [[1, 1], [1, 1]]),
  new KSmallestPairsRecord([1, 2], [3], 2, [[1, 3], [2, 3]]),
  new KSmallestPairsRecord([-5, 0, 3], [-2, 4], 4, [[-5, -2], [0, -2], [-5, 4], [3, -2]]),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
