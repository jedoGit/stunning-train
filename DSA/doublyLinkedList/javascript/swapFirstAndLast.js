// Implement a member function called swapFirstLast() that swaps the values of the first and last nodes of a doubly linked list.

// Output:

// The function should modify the doubly linked list in-place, swapping the values of the first and last nodes.

const Result = { PASS: "\x1b[92mPASS\x1b[0m", FAIL: "\x1b[91mFAIL\x1b[0m" };

class SwapFirstLastRecord {
  constructor(values, expected) {
    this.values = values;
    this.expected = expected;
  }
}

class Node {
  constructor(value) {
    this.value = value;
    this.next = null;
    this.prev = null;
  }
}

class DoublyLinkedList {
  constructor(values) {
    this.head = null;
    this.tail = null;
    this.length = 0;

    values.forEach((value) => this.push(value));
  }

  push(value) {
    const newNode = new Node(value);

    if (!this.head) {
      this.head = newNode;
      this.tail = newNode;
    } else {
      this.tail.next = newNode;
      newNode.prev = this.tail;
      this.tail = newNode;
    }

    this.length++;
    return this;
  }

  toArray() {
    const values = [];
    let current = this.head;
    while (current !== null) {
      values.push(current.value);
      current = current.next;
    }
    return values;
  }

  toArrayBackward() {
    const values = [];
    let current = this.tail;
    while (current !== null) {
      values.push(current.value);
      current = current.prev;
    }
    return values;
  }
}

class Solution {
  swapFirstLast(list) {
    // Check if there's less than 2 nodes in the DoublyLinkedList, then return
    // There's nothing to swap
    if (list.length < 2) {
      return;
    }

    // Store the value only! Not the Node!
    // Then reassign the value
    const temp = list.head.value;

    list.head.value = list.tail.value;

    list.tail.value = temp;
  }
}

function testSolution(record) {
  const solution = new Solution();
  const list = new DoublyLinkedList(record.values);
  solution.swapFirstLast(list);
  const result = list.toArray();
  const backward = list.toArrayBackward();
  const expectedBackward = [...record.expected].reverse();
  const pass =
    JSON.stringify(result) === JSON.stringify(record.expected) &&
    JSON.stringify(backward) === JSON.stringify(expectedBackward);

  console.log(`Input: ${JSON.stringify(record.values)}`);
  console.log(`Expected: ${JSON.stringify(record.expected)}`);
  console.log(`Result: ${JSON.stringify(result)}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new SwapFirstLastRecord([], []),
  new SwapFirstLastRecord([1], [1]),
  new SwapFirstLastRecord([1, 2], [2, 1]),
  new SwapFirstLastRecord([1, 2, 3, 4], [4, 2, 3, 1]),
  new SwapFirstLastRecord([1, 2, 3, 4, 5], [5, 2, 3, 4, 1]),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
