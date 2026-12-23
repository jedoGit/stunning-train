// Implement a member function called swapPairs() that swaps every two adjacent nodes of a doubly linked list.
// Note: This DoublyLinkedList does not have a tail pointer which will make the implementation easier.

// Output:
// The function should modify the doubly linked list in-place, swapping every two adjacent nodes.

// Constraints:
// You can only traverse the doubly linked list once.

const Result = { PASS: "\x1b[92mPASS\x1b[0m", FAIL: "\x1b[91mFAIL\x1b[0m" };

class SwapPairsRecord {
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
    this.length = 0;

    values.forEach((value) => this.push(value));
  }

  push(value) {
    const newNode = new Node(value);

    if (!this.head) {
      this.head = newNode;
    } else {
      let current = this.head;
      while (current.next !== null) {
        current = current.next;
      }
      current.next = newNode;
      newNode.prev = current;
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
    let current = this.head;
    while (current !== null && current.next !== null) {
      current = current.next;
    }
    while (current !== null) {
      values.push(current.value);
      current = current.prev;
    }
    return values;
  }
}

class Solution {
  swapPairs(list) {
    // Let's create a dummy node where the next pointer points to the head.
    // Also create a prev pointer to point to the dummy node
    const dummy = new Node(0);
    dummy.next = list.head;
    let prev = dummy;

    // We're going to traverse through the DLL
    // I recommend to use diagrams.net to visualize this algorithm
    while (list.head !== null && list.head.next !== null) {
      const firstNode = list.head;
      const secondNode = list.head.next;

      // take care of the next pointers
      prev.next = secondNode;
      firstNode.next = secondNode.next;
      secondNode.next = firstNode;

      // take care of the prev pointers
      secondNode.prev = prev;
      firstNode.prev = secondNode;
      if (firstNode.next !== null) {
        firstNode.next.prev = firstNode;
      }

      // then move the head and prev pointers
      list.head = firstNode.next;
      prev = firstNode;
    }

    // Cleanup
    // move head dummy.next and sever the dummy connection
    list.head = dummy.next;
    if (list.head) list.head.prev = null;
  }
}

function testSolution(record) {
  const solution = new Solution();
  const list = new DoublyLinkedList(record.values);
  solution.swapPairs(list);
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
  new SwapPairsRecord([], []),
  new SwapPairsRecord([1], [1]),
  new SwapPairsRecord([1, 2], [2, 1]),
  new SwapPairsRecord([1, 2, 3], [2, 1, 3]),
  new SwapPairsRecord([1, 2, 3, 4], [2, 1, 4, 3]),
  new SwapPairsRecord([1, 2, 3, 4, 5], [2, 1, 4, 3, 5]),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
