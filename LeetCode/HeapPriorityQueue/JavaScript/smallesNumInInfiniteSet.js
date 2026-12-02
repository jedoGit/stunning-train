// You have a set which contains all positive integers [1, 2, 3, 4, 5, ...].

// Implement the SmallestInfiniteSet class:

// SmallestInfiniteSet() Initializes the SmallestInfiniteSet object to contain all positive integers.
// int popSmallest() Removes and returns the smallest integer contained in the infinite set.
// void addBack(int num) Adds a positive integer num back into the infinite set, if it is not already in the infinite set.

// Example 1:

// Input
// ["SmallestInfiniteSet", "addBack", "popSmallest", "popSmallest", "popSmallest", "addBack", "popSmallest", "popSmallest", "popSmallest"]
// [[], [2], [], [], [], [1], [], [], []]
// Output
// [null, null, 1, 2, 3, null, 1, 4, 5]

// Explanation
// SmallestInfiniteSet smallestInfiniteSet = new SmallestInfiniteSet();
// smallestInfiniteSet.addBack(2);    // 2 is already in the set, so no change is made.
// smallestInfiniteSet.popSmallest(); // return 1, since 1 is the smallest number, and remove it from the set.
// smallestInfiniteSet.popSmallest(); // return 2, and remove it from the set.
// smallestInfiniteSet.popSmallest(); // return 3, and remove it from the set.
// smallestInfiniteSet.addBack(1);    // 1 is added back to the set.
// smallestInfiniteSet.popSmallest(); // return 1, since 1 was added back to the set and
//                                    // is the smallest number, and remove it from the set.
// smallestInfiniteSet.popSmallest(); // return 4, and remove it from the set.
// smallestInfiniteSet.popSmallest(); // return 5, and remove it from the set.

// Constraints:

// 1 <= num <= 1000
// At most 1000 calls will be made in total to popSmallest and addBack.

// TC: O(1) constant time to add and pop from the set
// SC: O(h+s) worst case is we keep adding to the set. Since we use a min-heap and a set, our space complexity will be the size of the heap and the set

const Result = { PASS: "\x1b[92mPASS\x1b[0m", FAIL: "\x1b[91mFAIL\x1b[0m" };

// Minimal local stand-in for the datastructures-js v5 MinPriorityQueue that LeetCode
// preloads (https://github.com/datastructures-js/priority-queue/blob/v5/README.md).
// dequeue() returns { element, priority } just like the v5 library.
class MinPriorityQueue {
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
      if (heap[parent] <= heap[i]) break;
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
        let smallest = i;
        if (left < heap.length && heap[left] < heap[smallest]) smallest = left;
        if (right < heap.length && heap[right] < heap[smallest]) smallest = right;
        if (smallest === i) break;
        [heap[smallest], heap[i]] = [heap[i], heap[smallest]];
        i = smallest;
      }
    }
    return { element: top, priority: top };
  }
}

class SmallestInfiniteSetRecord {
  constructor(operations, args, expected) {
    this.operations = operations;
    this.args = args;
    this.expected = expected;
  }
}

class Solution {
  constructor() {
    // Use min heap from library https://github.com/datastructures-js/priority-queue/blob/v5/README.md
    // This library is loaded by leetcode. Check the language setting for information
    // We also need to keep track of the last minimum we popped as well as the number we added

    // Here, we use the min heap to return the min value in constant time
    // We also, use a set to check if a value has been added to the heap in constant time

    this.h = new MinPriorityQueue();
    this.lastMin = 1;
    this.numSet = new Set();
  }

  /**
   * @return {number}
   */
  popSmallest() {
    // To pop from the set, first, we check our heap if it not empty.
    // If it's not empty, we pop the root of the heap and delete it from the set then return
    // if it's empty, we'll return the lastmin value incremented. We then increment the lastmin value by 1

    if (!this.h.isEmpty()) {
      const smallest = this.h.dequeue().element;
      this.numSet.delete(smallest);
      return smallest;
    }

    // Here, we post increment lastMin... this means we return the current value of lastMin then we increment lastMin
    // This is the same as temp = lastMin; lastMin = lastMin +  1; return temp
    return this.lastMin++;
  }

  /**
   * @param {number} num
   * @return {void}
   */
  addBack(num) {
    // Everytime we add to the set, we first check if the number has been added to the set or if the number
    // is greater or equal to the lastmin... if so, we just return
    // Otherwise, we add it to the heap and our set.
    if (num >= this.lastMin || this.numSet.has(num)) return;

    this.h.enqueue(num);
    this.numSet.add(num);
  }
}

function testSolution(record) {
  const solution = new Solution();

  const results = record.operations.map((operation, i) => {
    if (operation === "SmallestInfiniteSet") return null;

    const result = solution[operation](...record.args[i]);
    return result === undefined ? null : result;
  });

  const pass = results.every((result, i) => result === record.expected[i]);

  console.log(`Input: operations = ${JSON.stringify(record.operations)}`);
  console.log(`       args = ${JSON.stringify(record.args)}`);
  console.log(`Expected: ${JSON.stringify(record.expected)}`);
  console.log(`Result: ${JSON.stringify(results)}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new SmallestInfiniteSetRecord(
    [
      "SmallestInfiniteSet",
      "addBack",
      "popSmallest",
      "popSmallest",
      "popSmallest",
      "addBack",
      "popSmallest",
      "popSmallest",
      "popSmallest",
    ],
    [[], [2], [], [], [], [1], [], [], []],
    [null, null, 1, 2, 3, null, 1, 4, 5]
  ),
  new SmallestInfiniteSetRecord(
    ["SmallestInfiniteSet", "popSmallest", "popSmallest", "popSmallest"],
    [[], [], [], []],
    [null, 1, 2, 3]
  ),
  new SmallestInfiniteSetRecord(
    [
      "SmallestInfiniteSet",
      "popSmallest",
      "popSmallest",
      "popSmallest",
      "popSmallest",
      "addBack",
      "addBack",
      "addBack",
      "popSmallest",
      "popSmallest",
      "popSmallest",
      "popSmallest",
    ],
    [[], [], [], [], [], [3], [1], [2], [], [], [], []],
    [null, 1, 2, 3, 4, null, null, null, 1, 2, 3, 5]
  ),
  new SmallestInfiniteSetRecord(
    ["SmallestInfiniteSet", "popSmallest", "addBack", "addBack", "popSmallest", "popSmallest"],
    [[], [], [1], [1], [], []],
    [null, 1, null, null, 1, 2]
  ),
  new SmallestInfiniteSetRecord(
    ["SmallestInfiniteSet", "addBack", "addBack", "popSmallest", "popSmallest"],
    [[], [5], [1], [], []],
    [null, null, null, 1, 2]
  ),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
