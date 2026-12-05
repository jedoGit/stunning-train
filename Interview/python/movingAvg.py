# 16.  Moving average of the last n values (deque). Key idea: deque(maxlen=n) drops the oldest for you.

# sample input:
# stream = [10, 20, 30, 40, 50, 15, 25, 35]
# window_size = 3

from collections import deque

def moving_average(values: list[int], n: int) -> list[int]:
    # idea is to have a deque and fill the deque with n values from the stream
    # each iteration, take from one end of the queue and add on the other end.
    # You'll compute the average using the values in the deque.

    window = deque(maxlen=n) # setting maxlen to n will let the deque automatically remove the element from the left and add the new element to the right when the queue is full
    res = []

    for value in values:
        window.append(value)

        # Let's compute the avg at this instant, take the sum of all elements in the window and divide it by the current length of the window
        cur_avg = sum(window) / len(window)
        res.append(cur_avg)

    return res


def main():
    test_inputs = [
        ([10, 20, 30, 40, 50, 15, 25, 35], 3),
        ([5, 15], 5),
        ([10, 20, 30, 40, 50, 15, 25, 35], 1),
        ([-10.0, 10.0, 5.5, -2.5, 12.0], 2),
        ([], 2),
    ]

    for stream, window_size in test_inputs:
        print(f"Input stream: {stream}, n: {window_size}")
        print(f"Moving Average: {moving_average(stream, window_size)}\n")

if __name__ == "__main__":
    main()
