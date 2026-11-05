
import time
import random
import matplotlib.pyplot as plt

def insertionSort(arr):
    for j in range(1, len(arr)):
        key = arr[j]
        i = j - 1
        while i >= 0 and key < arr[i]:
            arr[i + 1] = arr[i]
            i -= 1
        arr[i + 1] = key
    return arr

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

def quickSort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]         
    smaller = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    bigger = [x for x in arr if x > pivot]
    return quickSort(smaller) + equal + quickSort(bigger)

def makeData(kind, n):
    if kind == "sorted":
        return list(range(n))
    if kind == "reversed":
        return list(range(n, 0, -1))
    data = list(range(n))
    random.shuffle(data)
    return data

def timeIt(sortFunction, data):
    arr = data[:]                        
    start = time.perf_counter()
    sortFunction(arr)
    return time.perf_counter() - start

random.seed(1)
sizes = [1000, 3000, 10000, 30000, 100000]       
algorithms = {"insertion": insertionSort, "merge": mergeSort, "quick": quickSort, "sorted()": sorted}
INSERTION_LIMIT = 10000                           

plt.figure(figsize=(15, 4.5))
for k, kind in enumerate(["sorted", "reversed", "random"]):
    times = {name: [] for name in algorithms}
    for n in sizes:
        data = makeData(kind, n)
        for name in algorithms:
            if name == "insertion" and n > INSERTION_LIMIT:
                continue
            times[name].append(timeIt(algorithms[name], data))
            print(kind, name, n, round(times[name][-1], 5), "s")
    plt.subplot(1, 3, k + 1)
    for name in algorithms:
        plt.loglog(sizes[:len(times[name])], times[name], marker="o", label=name)
    plt.title(kind + " data")
    plt.xlabel("n")
    plt.ylabel("time (seconds)")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()

plt.tight_layout()
plt.savefig("benchmark.png", dpi=150)
plt.show()
