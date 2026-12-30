// Problem:
// Implement a member function called findMiddleNode() that finds and returns the middle node of the linked list.

// Note: this LinkedList implementation does not have a length member variable.

// Output:
// Return the middle node of the linked list.
// If the list has an even number of nodes, return the second middle node (the one closer to the end).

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

class FindMiddleNodeRecord {
  constructor(values, expected) {
    this.values = values;
    this.expected = expected;
  }
}

class Solution {
  /**
   * Returns the middle node of the linked list (second middle for even length).
   * @param {LinkedList} list
   * @return {Node|null}
   */
  findMiddleNode(list) {
    // We do not have a node
    if (list.head === null) {
      return null;
    }

    // We only have exactly 1 node
    if (list.head === list.tail) {
      return list.head;
    }

    // At this point, we know we have at least 1 node
    // We'll use a slow and a fast pointer. Both will initially point to head
    // Slow pointer will move one node at a time, fast pointer will move 2 nodes at a time
    // Move both pointers until fast points to null.

    let slow = list.head;
    let fast = list.head;

    // we will stop looping until the fast pointer is null
    while (fast !== null && fast.next !== null) {
      // move slow one step
      slow = slow.next;
      // move fast two steps
      fast = fast.next.next;
    }

    // Return the slow pointers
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
  const node = solution.findMiddleNode(list);
  const result = node === null ? null : node.value;
  const pass = result === record.expected;

  console.log(`Input: ${record.values.length ? record.values.join(" -> ") : "(empty)"}`);
  console.log(`Expected: ${record.expected === null ? "null" : record.expected}`);
  console.log(`Result: ${result === null ? "null" : result}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new FindMiddleNodeRecord([1, 2, 3, 4, 5], 3),
  new FindMiddleNodeRecord([1, 2, 3, 4, 5, 6], 4),
  new FindMiddleNodeRecord([1, 2], 2),
  new FindMiddleNodeRecord([7], 7),
  new FindMiddleNodeRecord([], null),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
