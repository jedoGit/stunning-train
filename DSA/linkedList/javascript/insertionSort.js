// Write  insertionSort() method that sorts a singly linked list in ascending order using the Insertion Sort algorithm. The method should take no input arguments.
// The insertionSort() method should sort the linked list in place by repeatedly inserting each unsorted node into its correct position in the sorted part of the list.  If the length of the linked list is less than 2, the method should simply return because the list is already sorted.  After the sort, the method should update the head and tail pointers of the linked list to point to the first and last nodes, respectively.
// The implementation should start with a sortedListHead variable that initially points to the head of the list, and a unsortedListHead variable that initially points to the second node in the list (if it exists).  The method should then iterate through the unsorted part of the list and insert each node into its correct position in the sorted part of the list.
// If a node in the unsorted part of the list is less than the head of the sorted part of the list, it should become the new head of the sorted list. Otherwise, the method should iterate through the sorted part of the list using a searchPointer variable until it finds the correct position to insert the node.  The node should then be inserted into the sorted list by updating the next reference of the previous node to point to the new node, and the next reference of the new node to point to the next node in the sorted part of the list.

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

class InsertionSortRecord {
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
  insertionSort(list) {
    if (list.length < 2) {
      return; // List is already sorted
    }

    // We use two pointers, one pointing to the head, the other pointing
    // to the next node. In an insertion sort algo, we alway start in the second element and compare
    let sortedListHead = list.head;
    let unsortedListHead = list.head.next;

    // We initially set the sortedListHead.next to null because later on, we will
    // update this pointer
    sortedListHead.next = null;

    // We always start in the second element and compare.
    // We traverse through the unsortedListHead pointer
    while (unsortedListHead !== null) {
      let current = unsortedListHead;
      unsortedListHead = unsortedListHead.next;

      if (current.value < sortedListHead.value) {
        current.next = sortedListHead;
        sortedListHead = current;
      } else {
        let searchPointer = sortedListHead;

        while (
          searchPointer.next !== null &&
          current.value > searchPointer.next.value
        ) {
          searchPointer = searchPointer.next;
        }
        current.next = searchPointer.next;
        searchPointer.next = current;
      }
    }

    list.head = sortedListHead;
    let temp = list.head;
    while (temp.next !== null) {
      temp = temp.next;
    }
    list.tail = temp;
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
  solution.insertionSort(list);
  const result = list.toArray();
  const expectedTail = record.expected.length ? record.expected[record.expected.length - 1] : null;
  const resultTail = list.tail ? list.tail.value : null;
  const pass =
    JSON.stringify(result) === JSON.stringify(record.expected) &&
    resultTail === expectedTail;

  console.log(`Input: ${record.values.length ? record.values.join(" -> ") : "(empty)"}`);
  console.log(`Expected: ${record.expected.length ? record.expected.join(" -> ") : "(empty)"}`);
  console.log(`Result: ${result.length ? result.join(" -> ") : "(empty)"}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new InsertionSortRecord([4, 2, 6, 5, 1, 3], [1, 2, 3, 4, 5, 6]),
  new InsertionSortRecord([1, 2, 3, 4], [1, 2, 3, 4]),
  new InsertionSortRecord([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
  new InsertionSortRecord([3, 1, 3, 2, 1], [1, 1, 2, 3, 3]),
  new InsertionSortRecord([2, 1], [1, 2]),
  new InsertionSortRecord([7], [7]),
  new InsertionSortRecord([], []),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
