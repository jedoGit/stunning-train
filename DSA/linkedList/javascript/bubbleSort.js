// Implement the bubble sort algorithm in a singly linked list.
// The linked list will contain integer elements.
// You need to write a method bubbleSort() within the LinkedList class. This method will sort the linked list in ascending order using the Bubble Sort algorithm.
// The Bubble Sort algorithm works by comparing each pair of adjacent elements in the list and swapping them if they are in the wrong order. The pass through the list is repeated until the list is sorted.
// Here is a brief overview of the steps involved in implementing the bubble sort algorithm:
// Check if the length of the linked list is less than 2. If it is, the list is already sorted, so the method should return immediately.
// Initialize a Node object sortedUntil to null. This will act as a marker to the end of the sorted portion of the list.
// Set up a while loop that continues as long as sortedUntil does not equal the second node in the list (this.head.next).
// Within this loop, start from the head of the list and compare the value of the current node with the value of the next node.
// If the value of the current node is greater than the value of the next node, swap the values.
// Continue comparing and swapping until you reach the node before sortedUntil.
// At the end of each pass through the list, set sortedUntil to the last node that was examined. This marks the end of the sorted portion of the list and the start of the unsorted portion for the next pass.
// The algorithm continues until the list is fully sorted.

// Please make sure your code follows the above steps to implement the bubble sort method correctly.
// You may assume that all values in the list are integers. Also, please note that your bubbleSort() method should not return any value; it should sort the linked list in-place. That is, it should modify the original linked list rather than creating and returning a new, sorted list.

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
    this.length = 0;
  }

  push(value) {
    const newNode = new Node(value);
    if (!this.head) {
      this.head = newNode;
    } else {
      this.tail.next = newNode;
    }
    this.tail = newNode;
    this.length++;
    return this;
  }

  toArray() {
    const values = [];
    let temp = this.head;
    while (temp !== null) {
      values.push(temp.value);
      temp = temp.next;
    }
    return values;
  }
}

class BubbleSortRecord {
  constructor(values, expected) {
    this.values = values;
    this.expected = expected;
  }
}

class Solution {
  /**
   * Sorts the linked list in place in ascending order.
   * @param {LinkedList} list
   * @return {void}
   */
  bubbleSort(list) {
    if (list.length < 2) return;

    // We use this pointer to signal the inner while loop when to end
    // This is initial pointing to null. After each completion in the inner while loop,
    // we update this sortedUntil pointer by moving it to the left.
    let sortedUntil = null;

    // The first pass, sortedUntil is null
    while (sortedUntil !== list.head.next) {
      // This is the pointer that points to the current node we're working
      let current = list.head;

      // Compare the values of the nodes and swap the values if the current value is greater than the next value
      while (current.next !== sortedUntil) {
        // This is the pointer to the next node
        let nextNode = current.next;

        if (current.value > nextNode.value) {
          const temp = current.value;
          current.value = nextNode.value;
          nextNode.value = temp;
        }

        current = current.next;
      }

      // Move the sortedUntil pointer to the left after completing the inner while loop
      sortedUntil = current;
    }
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
  solution.bubbleSort(list);
  const result = list.toArray();
  const pass = JSON.stringify(result) === JSON.stringify(record.expected);

  console.log(`Input: ${record.values.length ? record.values.join(" -> ") : "(empty)"}`);
  console.log(`Expected: ${record.expected.length ? record.expected.join(" -> ") : "(empty)"}`);
  console.log(`Result: ${result.length ? result.join(" -> ") : "(empty)"}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new BubbleSortRecord([4, 2, 6, 5, 1, 3], [1, 2, 3, 4, 5, 6]),
  new BubbleSortRecord([1, 2, 3, 4], [1, 2, 3, 4]),
  new BubbleSortRecord([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
  new BubbleSortRecord([3, 1, 3, 2, 1], [1, 1, 2, 3, 3]),
  new BubbleSortRecord([2, 1], [1, 2]),
  new BubbleSortRecord([7], [7]),
  new BubbleSortRecord([], []),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
