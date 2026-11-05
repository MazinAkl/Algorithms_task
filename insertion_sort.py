import time
import random


def insertionSort(arr):
    n = len(arr)
    comparisons = 0
    shifts = 0
    for j in range(1, n):
        key = arr[j]
        i = j - 1
        while i >= 0 and key < arr[i]:
            arr[i + 1] = arr[i]
            i -= 1
            shifts += 1
            comparisons += 1
        if i >= 0:
            comparisons += 1      
        arr[i + 1] = key
    return comparisons, shifts


def mergeSort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = mergeSort(arr[:mid])
    right = mergeSort(arr[mid:])
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]

def makeRandom(n):
    arr = list(range(n))
    random.shuffle(arr)
    return arr


random.seed(1)
sizes = [100, 500, 1000, 2000, 3000, 4000, 5000]
sortedTime = []
reverseTime = []
randomTime = []
mergeTime = []

for n in sizes:
    arr = list(range(n))                      
    start = time.perf_counter()
    c1, s1 = insertionSort(arr)
    sortedTime.append((time.perf_counter() - start) * 1000)
    arr = list(range(n, 0, -1))               
    start = time.perf_counter()
    c2, s2 = insertionSort(arr)
    reverseTime.append((time.perf_counter() - start) * 1000)
    arr = makeRandom(n)                      
    start = time.perf_counter()
    c3, s3 = insertionSort(arr)
    randomTime.append((time.perf_counter() - start) * 1000)
    arr = makeRandom(n)                       
    start = time.perf_counter()
    mergeSort(arr)
    mergeTime.append((time.perf_counter() - start) * 1000)

print("Table 1: running time (ms)")
print("n | sorted | reverse | random | merge sort (random)")
for k in range(len(sizes)):
    print(sizes[k], "|", round(sortedTime[k], 3), "|", round(reverseTime[k], 3), "|",
          round(randomTime[k], 3), "|", round(mergeTime[k], 3))


print()
print("Table 2: compare with O(n) and O(n^2)  (microseconds)")
print("n | sorted/n | reverse/n^2 | random/n^2")
for k in range(len(sizes)):
    n = sizes[k]
    print(n, "|", round(sortedTime[k] * 1000 / n, 4), "|", round(reverseTime[k] * 1000 / (n * n), 5),
          "|", round(randomTime[k] * 1000 / (n * n), 5))


print()
print("At n =", sizes[-1], "(comparisons, shifts)")
print("sorted :", c1, s1)
print("reverse:", c2, s2)
print("random :", c3, s3)
print("insertion sort", round(randomTime[-1], 2), "ms  vs  merge sort", round(mergeTime[-1], 2),
      "ms  (random input)")