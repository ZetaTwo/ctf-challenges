#!/usr/bin/env python3

from array import array
from pwn import *

HOST = "localhost"
PORT = 8001

def kadane(data: array[int]):
    length = len(data)

    if length == 0:
        return (0, 0, 0)

    if length == 1:
        return (data[0], 0, 1)

    # Kadane's algorithm with index tracking
    max_sum = data[0]
    current_sum = max_sum
    start = 0
    end = 1
    temp_start = 0

    for i in range(1, length):
        value = data[i]

        if current_sum < 0:
            current_sum = value
            temp_start = i
        else:
            current_sum += value

        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i + 1

    return (max_sum, start, end)

with open('data', 'rb') as f:
    data = array('b')
    data.frombytes(f.read())
    #data = list(data)

_, start_index, end_index = kadane(data)

print(start_index, end_index)

# finding subarray with largest sum then calls some function with those indices
# 621773 632854
# patched the binary to set the values statically instead of computing them from the slow function
# Flag: LiveCTF{bl4zing_f4st_0h_y3ah}

