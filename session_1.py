#Task-1

import numpy as np
prices_list = [5 + (i * 37) % 496 for i in range(200000)]
prices_array = np.array(prices_list)

print("lenth of list:",len(prices_list))
print("size of numpy array:",prices_array.size)
print("sum of all prices:",prices_array.sum())

print("==============")


# Task-2   speed compare


import time

list_times = []

for i in range(3):
    start = time.perf_counter()
    gst_list = [price * 1.18 for price in prices_list]
    end = time.perf_counter()
    list_times.append(end - start)

list_time = min(list_times)

array_times = []

for i in range(3):
    start = time.perf_counter()
    gst_arr = [price * 1.18 for price in prices_list]
    end = time.perf_counter()
    array_times.append(end - start)

array_time = min(array_times)

list_ms = list_time * 1000
array_ms = array_time * 1000


speed_up = list_time / array_time

print("List Comprehension Time:", round(list_ms, 3), "ms")
print("NumPy Array Time:", round(array_ms, 3), "ms")
print("Speed-up:", round(speed_up, 1), "times")

print("==============")

#task_3 memory comparition

import sys
import numpy as np

prices_small = np.array(prices_list, dtype = np.int16)

list_memory = sys.getsizeof(prices_list) + sum(sys.getsizeof(p) for p in prices_list)

array_memory = prices_array.nbytes

small_memory = prices_small.nbytes

memory_ratio = list_memory/small_memory

print("Python List Memory:", list_memory, "bytes")
print("NumPy Array Memory:", array_memory, "bytes")
print("Small NumPy Array Memory:", small_memory, "bytes")
print("List is", round(memory_ratio, 1), "times bigger than prices_small")

print("==============")

# Task 4: Final Results

total_gst_array = np.sum(prices_array * 0.18)


total_discount_array = np.sum(prices_array * 0.95)


total_gst_list = sum(p * 0.18 for p in prices_list)

total_discount_list = sum(p * 0.95 for p in prices_list)

print("total gST payable (18%):", round(total_gst_array, 2))

print("total value after 5% festival discount:", round(total_discount_array, 2))

print("gST check:", abs(total_gst_array - total_gst_list) < 0.01)

print("discount check:", abs(total_discount_array - total_discount_list) < 0.01)
