// Problem:
// Implement a member function called findKthFromEnd(k) that finds and returns the kth node from the end of the linked list.

// Note: this LinkedList implementation does not have a length member variable.

// Output:
// Return the kth node from the end of the linked list.
// If the value of k is greater than or equal to the number of nodes in the list, return null.

// Constraints:
// You are not allowed to use any additional data structures (such as arrays) or modify the existing data structure.
// You can only traverse the linked list once.

const Result = { PASS: "\x1b[92mPASS\x1b[0m", FAIL: "\x1b[91mFAIL\x1b[0m" };

class Node {
  constructor(value) {
    this.value = value;
    this.next = null;
  }
}

class LinkedList {
  constructor() {
    this.head = null;
    this.tail = null;
  }

  push(value) {
    const newNode = new Node(value);
    if (!this.head) {
      this.head = newNode;
    } else {
      this.tail.next = newNode;
    }
    this.tail = newNode;
    return this;
  }
}

class FindKthFromEndRecord {
  constructor(values, k, expected) {
    this.values = values;
    this.k = k;
    this.expected = expected;
  }
}

class Solution {
  /**
   * Returns the kth node from the end of the linked list.
   * @param {LinkedList} list
   * @param {number} k
   * @return {Node|null}
   */
  findKthFromEnd(list, k) {
    // This is somekind of a sliding window problem
    // we'll use a fast and slow pointer

    let slow = list.head;
    let fast = list.head;

    // First, we'll need to move the fast pointer one step at
    // a time, until k-1. If we hit a null, it means
    // k is too large for the size of the LL
    for (let i = 0; i < k; i++) {
      if (fast === null) {
        return null;
      }

      fast = fast.next;
    }

    // At the point, now we have a sliding window. The slow points at the head,
    // the fast, points at k-1 node from the head.
    // Moving both pointers until fast hits null, then, the slow pointer
    // is the kth node from the tail.

    // Move both pointer one step at a time until fast equals null
    while (fast !== null) {
      slow = slow.next;
      fast = fast.next;
    }

    // we return the slow pointer
    return slow;
  }
}

function buildList(values) {
  const list = new LinkedList();
  for (const value of values) {
    list.push(value);
  }
  return list;
}

function testSolution(record) {
  const solution = new Solution();
  const list = buildList(record.values);
  const node = solution.findKthFromEnd(list, record.k);
  const result = node === null ? null : node.value;
  const pass = result === record.expected;

  console.log(`Input: ${record.values.length ? record.values.join(" -> ") : "(empty)"}, k = ${record.k}`);
  console.log(`Expected: ${record.expected === null ? "null" : record.expected}`);
  console.log(`Result: ${result === null ? "null" : result}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new FindKthFromEndRecord([1, 2, 3, 4, 5], 2, 4),
  new FindKthFromEndRecord([1, 2, 3, 4, 5], 1, 5),
  new FindKthFromEndRecord([1, 2, 3, 4, 5], 5, 1),
  new FindKthFromEndRecord([1, 2, 3, 4, 5], 6, null),
  new FindKthFromEndRecord([7], 1, 7),
  new FindKthFromEndRecord([], 1, null),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
