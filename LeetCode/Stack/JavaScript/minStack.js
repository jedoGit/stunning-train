// Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.

// Implement the MinStack class:

// MinStack() initializes the stack object.
// void push(int val) pushes the element val onto the stack.
// void pop() removes the element on the top of the stack.
// int top() gets the top element of the stack.
// int getMin() retrieves the minimum element in the stack.
// You must implement a solution with O(1) time complexity for each function.

// Example 1:

// Input
// ["MinStack","push","push","push","getMin","pop","top","getMin"]
// [[],[-2],[0],[-3],[],[],[],[]]

// Output
// [null,null,null,null,-3,null,0,-2]

// Explanation
// MinStack minStack = new MinStack();
// minStack.push(-2);
// minStack.push(0);
// minStack.push(-3);
// minStack.getMin(); // return -3
// minStack.pop();
// minStack.top();    // return 0
// minStack.getMin(); // return -2

// Constraints:

// -231 <= val <= 231 - 1
// Methods pop, top and getMin operations will always be called on non-empty stacks.
// At most 3 * 104 calls will be made to push, pop, top, and getMin.

// TC: O(1), for push, pop, top, and getMin
// SC: O(n), we're maintaining 2 stacks to hold elements

const Result = { PASS: "\x1b[92mPASS\x1b[0m", FAIL: "\x1b[91mFAIL\x1b[0m" };

class MinStackRecord {
  constructor(operations, args, expected) {
    this.operations = operations;
    this.args = args;
    this.expected = expected;
  }
}

var MinStack = function () {
  this.stack = [];
  this.minStack = [];
};

/**
 * @param {number} val
 * @return {void}
 */
MinStack.prototype.push = function (val) {
  this.stack.push(val);
  // To push values to the min stack, we need to find the min between the current val from the input and what's currently in the top of the min stack
  val = Math.min(val, this.minStack.length !== 0 ? this.minStack.at(-1) : val);
  this.minStack.push(val);
};

/**
 * @return {void}
 */
MinStack.prototype.pop = function () {
  // We make sure we pop both stacks
  this.stack.pop();
  this.minStack.pop();
};

/**
 * @return {number}
 */
MinStack.prototype.top = function () {
  // the top should only return the top from the main stack
  return this.stack.at(-1);
};

/**
 * @return {number}
 */
MinStack.prototype.getMin = function () {
  // This function should return the top of the min stack
  return this.minStack.at(-1);
};

/**
 * Your MinStack object will be instantiated and called as such:
 * var obj = new MinStack()
 * obj.push(val)
 * obj.pop()
 * var param_3 = obj.top()
 * var param_4 = obj.getMin()
 */

class Solution {
  /**
   * @param {string[]} operations
   * @param {number[][]} args
   * @return {(number|null)[]}
   */
  minStack(operations, args) {
    let obj = null;
    const output = [];

    operations.forEach((operation, index) => {
      if (operation === "MinStack") {
        obj = new MinStack();
        output.push(null);
        return;
      }

      const value = obj[operation](...args[index]);
      output.push(value === undefined ? null : value);
    });

    return output;
  }
}

function testSolution(record) {
  const solution = new Solution();
  const result = solution.minStack(
    [...record.operations],
    record.args.map((arg) => [...arg]),
  );
  const pass = JSON.stringify(result) === JSON.stringify(record.expected);

  console.log(`Input: operations = ${JSON.stringify(record.operations)}, args = ${JSON.stringify(record.args)}`);
  console.log(`Expected: ${JSON.stringify(record.expected)}`);
  console.log(`Result: ${JSON.stringify(result)}`);
  console.log(pass ? Result.PASS : Result.FAIL);
}

const records = [
  new MinStackRecord(
    ["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"],
    [[], [-2], [0], [-3], [], [], [], []],
    [null, null, null, null, -3, null, 0, -2],
  ),
  new MinStackRecord(
    ["MinStack", "push", "top", "getMin"],
    [[], [5], [], []],
    [null, null, 5, 5],
  ),
  new MinStackRecord(
    ["MinStack", "push", "push", "push", "getMin", "pop", "getMin", "pop", "getMin", "top"],
    [[], [1], [1], [0], [], [], [], [], [], []],
    [null, null, null, null, 0, null, 1, null, 1, 1],
  ),
  new MinStackRecord(
    ["MinStack", "push", "push", "push", "getMin", "top", "pop", "pop", "getMin", "top"],
    [[], [3], [4], [5], [], [], [], [], [], []],
    [null, null, null, null, 3, 5, null, null, 3, 3],
  ),
];

records.forEach((record, index) => {
  console.log(`# Test case ${index + 1}`);
  testSolution(record);
  console.log("----------------------------------------");
});
