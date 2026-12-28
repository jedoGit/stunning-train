// Objective:
// You have a linked list where each node represents a binary digit (0 or 1). The goal of the binaryToDecimal function is to convert this binary number, represented by the linked list, into its decimal equivalent.

// How Binary to Decimal Conversion Works:
// In binary-to-decimal conversion, each position of a binary number corresponds to a specific power of 2, starting from the rightmost digit.
// The rightmost digit is multiplied by 2^0 (which equals 1).
// The next digit to the left is multiplied by 2^1 (which equals 2).
// The digit after that is multiplied by 2^2 (which equals 4). ... and so on.
// To find the decimal representation:
// Multiply each binary digit by its corresponding power of 2 value.
// Sum up all these products.

// Example Execution with Binary 101:
// Start with num = 0.
// Process 1 (from the head of the linked list): num = 0 * 2 + 1 = 1
// Process 0: num = 1 * 2 + 0 = 2
// Process 1: num = 2 * 2 + 1 = 5
// Return num, which is 5.

// Steps Involved in the Function:
// A variable num is initialized to 0, which will store our computed decimal number.
// Starting from the head of the linked list (the leftmost binary digit), iterate through each node until the end.
// For every node, double the current value of num (this is analogous to shifting in binary representation). Then, add the binary digit of the current node.
// Move to the next node and repeat until you've visited all nodes.
// Return the value in num, which now represents the decimal value of the binary number in the linked list.

const Result = { PASS: "[92mPASS[0m", FAIL: "[91mFAIL[0m" };

class Node {
  constructor(value) {
    this.value = value;
    this.next = null;
  }
}

class BinaryToDecimalRecord {
  constructor(bits, expected) {
    this.bits = bits;
    this.expected = expected;
  }
}

class Solution {
  /**
   * @param {Node|null} head - head of a linked list of binary digits (MSD first)
   * @return {number}
   */
  binaryToDecimal(head) {
    // Initialize a variable to capture results of addition to 0
    let num = 0;
    // Use a temp pointer to traverse throught the LL
    let temp = head;

    // Traverse through the LL and stop when you get past
    // through all the nodes in the LL
    while (temp !== null) {
      // Iterate through the values in the LL
      // starting in the head
      // Remember, the head is the MSD and the
      // tail is the LSD
      num = num * 2 + temp.value;

      temp = temp.next;
    }

    // Return the result of the addition
    return num;
  }
}

function buildList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new Node(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function testSolution(record) {
  const solution = new Solution();
  const head = buildList(record.bits);
  const result = solution.binaryToDecimal(head);
  const pass = result === record.expected;

  console.log(`Input: ${record.bits.length ? record.bits.join(" -> ") : "(empty)"}`);
  console.log(`Expected: ${record.expected}`);
  console.log(`Result: ${result}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new BinaryToDecimalRecord([1, 0, 1], 5),
  new BinaryToDecimalRecord([1, 1, 0], 6),
  new BinaryToDecimalRecord([0], 0),
  new BinaryToDecimalRecord([1], 1),
  new BinaryToDecimalRecord([1, 1, 1, 1], 15),
  new BinaryToDecimalRecord([], 0),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
