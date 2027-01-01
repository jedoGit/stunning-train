// Write a method called hasLoop that is part of the linked list class.
// The method should be able to detect if there is a cycle or loop present in the linked list.
// You are required to use Floyd's cycle-finding algorithm (also known as the "tortoise and the hare" algorithm) to detect the loop.
// This algorithm uses two pointers: a slow pointer and a fast pointer. The slow pointer moves one step at a time, while the fast pointer moves two steps at a time. If there is a loop in the linked list, the two pointers will eventually meet at some point. If there is no loop, the fast pointer will reach the end of the list.
// The method should follow these guidelines:

// Create two pointers, slow and fast, both initially pointing to the head of the linked list.
// Traverse the list with the slow pointer moving one step at a time, while the fast pointer moves two steps at a time.
// If there is a loop in the list, the fast pointer will eventually meet the slow pointer. If this occurs, the method should return true.
// If the fast pointer reaches the end of the list or encounters a null value, it means there is no loop in the list. In this case, the method should return false.

// Output:

// Return true if the linked list has a loop.
// Return false if the linked list does not have a loop.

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

class HasLoopRecord {
  /**
   * @param {number[]} values
   * @param {number} loopIndex index of the node the tail links back to, or -1 for no loop
   * @param {boolean} expected
   */
  constructor(values, loopIndex, expected) {
    this.values = values;
    this.loopIndex = loopIndex;
    this.expected = expected;
  }
}

class Solution {
  /**
   * Returns true if the linked list contains a loop.
   * @param {LinkedList} list
   * @return {boolean}
   */
  hasLoop(list) {
    // Initialize the slow and fast pointers to point to head
    let slow = list.head;
    let fast = list.head;

    // We need to stop the loop when the fast pointer points to null
    while (fast !== null && fast.next !== null) {
      // move the slow pointer one node at a time
      slow = slow.next;
      // move the fast pointer two nodes at a time
      fast = fast.next.next;

      // if we test that slow and fast pointers are equal,
      // then there is a loop and return true
      if (slow === fast) {
        return true;
      }
    }

    // If we exit the while loop, that means there's no loop
    return false;
  }
}

function buildList(values, loopIndex) {
  const list = new LinkedList();
  for (const value of values) {
    list.push(value);
  }

  if (loopIndex >= 0 && list.tail !== null) {
    let target = list.head;
    for (let i = 0; i < loopIndex; i++) {
      target = target.next;
    }
    list.tail.next = target;
  }

  return list;
}

function testSolution(record) {
  const solution = new Solution();
  const list = buildList(record.values, record.loopIndex);
  const result = solution.hasLoop(list);
  const pass = result === record.expected;

  const listText = record.values.length ? record.values.join(" -> ") : "(empty)";
  const loopText = record.loopIndex >= 0 ? `tail -> index ${record.loopIndex}` : "no loop";
  console.log(`Input: ${listText} (${loopText})`);
  console.log(`Expected: ${record.expected}`);
  console.log(`Result: ${result}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new HasLoopRecord([1, 2, 3, 4, 5], -1, false),
  new HasLoopRecord([1, 2, 3, 4, 5], 1, true),
  new HasLoopRecord([1, 2, 3, 4, 5], 0, true),
  new HasLoopRecord([1, 2, 3, 4, 5], 4, true),
  new HasLoopRecord([1], -1, false),
  new HasLoopRecord([1], 0, true),
  new HasLoopRecord([], -1, false),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
