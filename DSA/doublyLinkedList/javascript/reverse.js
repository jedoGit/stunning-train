// implement a member function called reverse() that reverses the nodes of a doubly linked list.
// Output:
// The function should modify the doubly linked list in-place, reversing the order of the nodes.
// Constraints:
// You can only reverse the nodes themselves, not just their values.

const Result = { PASS: "\x1b[92mPASS\x1b[0m", FAIL: "\x1b[91mFAIL\x1b[0m" };

class ReverseRecord {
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
  reverse(list) {
    // We'll use two pointers
    // Current pointer will initially point to the head
    // The temp pointer will initially point to null
    let current = list.head;
    let temp = null;

    while (current !== null) {
      // First, let's save the current.prev to temp
      temp = current.prev;
      // then we switch the current.prev and current.next
      current.prev = current.next;
      current.next = temp;

      // lastly, we update the current pointer to the next node
      current = current.prev;
    }

    // Once we're done switching the next and prev pointers of all the nodes,
    // we'll switch the head and the tail pointers.
    temp = list.head;
    list.head = list.tail;
    list.tail = temp;
  }
}

function testSolution(record) {
  const solution = new Solution();
  const list = new DoublyLinkedList(record.values);
  solution.reverse(list);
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
  new ReverseRecord([], []),
  new ReverseRecord([1], [1]),
  new ReverseRecord([1, 2], [2, 1]),
  new ReverseRecord([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
