# Practicum 6 - Sorting, Searching, and Big O

**Weeks 13-14 | Algorithms and Programming | TSI International Undergraduate Program**

**Prerequisites:** Python lists, loops, functions, recursion, and assertions.

**Practice:** [Student notebook](../Practice/Modul_10-11.ipynb) runs in Colab or Jupyter with Python 3.10 or later. All examples use standard Python.

By the end of the practicum, you should be able to trace and implement five algorithms, test their behavior on small inputs, and explain when sorting a list helps answer repeated queries.

## 1. Sorting foundations

Sorting puts items in order. Ascending order places smaller values first. Descending order places larger values first. An ascending list can contain equal neighbors.

This practicum sorts lists of integers in ascending order. Each sorting function returns a new list containing the same values, including duplicates. The input stays unchanged. A **stable** sort also keeps records with equal keys in their original relative order. That difference matters for records such as two batches with the same processing time.

```python
batch_ids = [42, 17, 31, 17]
assert sorted(batch_ids) == [17, 17, 31, 42]
assert sorted(batch_ids, reverse=True) == [42, 31, 17, 17]
assert batch_ids == [42, 17, 31, 17]
```

Python's `sorted()` returns a new list. The `list.sort()` method changes an existing list. Use the built-in sort in everyday Python work. In the notebook, implement the algorithms yourself and use the built-in only to check results. [Python Sorting HOW TO](https://docs.python.org/3.10/howto/sorting.html)

## 2. Bubble sort

Compare neighbors from left to right. Swap a pair when its left value is larger. After a full pass, the largest value in that pass sits at the right end. Leave that suffix alone on the next pass. If a pass makes no swaps, the list is already sorted.

```text
Copy the input.
For each remaining right boundary, moving it left after each pass:
    Compare neighbors up to that boundary.
    Swap each inverted pair and record whether a swap occurred.
    Stop if the entire pass made no swaps.
Return the copy.
```

| Pass | Start | End | Settled suffix |
| --- | --- | --- | --- |
| 1 | [4, 2, 3, 1] | [2, 3, 1, 4] | [4] |
| 2 | [2, 3, 1, 4] | [2, 1, 3, 4] | [3, 4] |
| 3 | [2, 1, 3, 4] | [1, 2, 3, 4] | [2, 3, 4] |

Try one pass. The last item reaches its final position even though earlier items may still be out of order.

```python
values = [4, 2, 3, 1]
for i in range(len(values) - 1):
    if values[i] > values[i + 1]:
        values[i], values[i + 1] = values[i + 1], values[i]

assert values == [2, 3, 1, 4]
```

Use a strict comparison to preserve the order of equal items. The final pair in a pass starts one position before the pass boundary because the code reads `i + 1`.

<!-- TODO(media): Animate adjacent comparisons, swaps, and the settled suffix after each pass. -->

## 3. Merge sort

Merge sort splits the list into two halves, sorts each half by recursion, and **merges** the resulting sorted lists. Merging means repeatedly taking the smaller of the next two available values. When one side is exhausted, append the rest of the other side.

```text
If the input has zero or one item, return a copy.
Split the input at the middle.
Recursively sort each half.
Merge the two sorted halves and return the result.
```

For `[7, 2, 6, 3]`, split into `[7, 2]` and `[6, 3]`. Each splits into singletons and merges back to `[2, 7]` and `[3, 6]`. The final merge takes 2 from the left, 3 and 6 from the right, then appends 7 from the left.

The next snippet chooses the first item of a merge. The complete merge repeats this decision while both sides have items.

```python
left = [2, 7]
right = [2, 6]
i = j = 0

if left[i] <= right[j]:
    first = left[i]
    i += 1
else:
    first = right[j]
    j += 1

assert (first, i, j) == (2, 1, 0)
```

Taking from the left on ties preserves stability because that half came first in the input. Check both index bounds before comparing heads. Keep any unconsumed tail.

<!-- TODO(media): Animate the split tree and show how the two merge indices advance. -->

## 4. Quicksort

A **pivot** is the value used to divide the input into groups. Here, choose the last item as the pivot and make three lists. Items smaller than the pivot go left. Equal items stay together. Larger items go right. Recursively sort the smaller and larger groups, then concatenate the results with the equal group in the middle.

```text
If the input has zero or one item, return a copy.
Choose the last value as pivot.
Collect values into less, equal, and greater groups.
Return quicksort(less) + equal + quicksort(greater).
```

For `[6, 2, 6, 1, 4]` with pivot 4, the groups are `[2, 1]`, `[4]`, and `[6, 6]`. Sorting the side groups yields `[1, 2, 4, 6, 6]`. The next example isolates the equal group to show that partitioning keeps repeated values.

```python
values = [6, 2, 6, 1, 6]
pivot = values[-1]
equal = []
for value in values:
    if value == pivot:
        equal.append(value)

assert equal == [6, 6, 6]
```

The equal group always contains the pivot, so both recursive subproblems are smaller than the current one. Recursing on a group that still contains every input value can prevent termination. The three-list version uses simpler state than an in-place partition, and its memory costs are included in Section 8.

<!-- TODO(media): Animate pivot selection, the three groups, and balanced versus uneven splits. -->

## 5. Search contracts

A search result is a zero-based index in the list passed to the function. Both searches return `-1` when no item matches. Check for `-1` before indexing because Python interprets it as the last position of a nonempty list.

Linear search works on any ordering and returns the first match. Binary search requires ascending order and can return any matching index when duplicates exist. Its result refers to the sorted list supplied to it. For example, 42 is at index 0 in `[42, 17, 31]` and index 2 in `[17, 31, 42]`.

## 6. Linear search

Start at the first value and compare one item at a time. Return the index immediately on a match. A loop that reaches the end without a match returns `-1`.

```text
For each index and value from left to right:
    If the value equals the target, return the index.
Return -1.
```

Searching for 19 in `[42, 19, 27, 19]` checks indices 0 and 1, then returns 1. Searching for 50 checks all four items.

This separate example uses the same scan pattern to collect every matching index.

```python
positions = []
for index, value in enumerate([42, 19, 27, 19]):
    if value == 19:
        positions.append(index)

assert positions == [1, 3]
```

Put the missing-result return after the loop. A mismatch at the first item says nothing about the rest of the list.

<!-- TODO(media): Show the scan highlighting one item at a time for a present and an absent target. -->

## 7. Binary search

Binary search examines the midpoint of a sorted interval. If the midpoint equals the target, return its index. If the midpoint is smaller, the target can only be to the right. If it is larger, the target can only be to the left.

Use inclusive bounds `low` and `high`. They both refer to positions still under consideration. An empty interval has `low > high`.

```text
Start with low = 0 and high = length - 1.
While low <= high:
    Compute mid = (low + high) // 2.
    If values[mid] equals the target, return mid.
    If values[mid] is smaller, set low to mid + 1.
    Otherwise set high to mid - 1.
Return -1.
```

Find 31 in `[11, 17, 19, 27, 31, 42, 54]`.

| Step | low | high | mid | Value | Decision |
| --- | ---: | ---: | ---: | ---: | --- |
| 1 | 0 | 6 | 3 | 27 | Search indices 4 to 6 |
| 2 | 4 | 6 | 5 | 42 | Search index 4 only |
| 3 | 4 | 4 | 4 | 31 | Return 4 |

The first decision is small enough to run independently.

```python
values = [11, 17, 19, 27, 31, 42, 54]
low, high = 0, len(values) - 1
mid = (low + high) // 2

assert values[mid] == 27
assert values[mid + 1 : high + 1] == [31, 42, 54]
```

Exclude the already checked midpoint in either update. On a one-item interval, leaving a bound unchanged can make the loop repeat forever. Both searches in this practicum are iterative because both use loops.

<!-- TODO(media): Animate the candidate interval shrinking after each midpoint comparison. -->

## 8. Big O notation

### Choose an input size and a unit of work

Let `n` be the number of list items. Start by counting comparisons or probes. A **probe** means inspecting one candidate item, even if deciding what to do takes more than one comparison. Separately, estimate how much additional memory an implementation uses.

Big O is an **asymptotic upper bound**. For large enough `n`, a cost in `O(g(n))` stays at or below some fixed constant times `g(n)`. For example, `3n^2 + 5n + 8` is `O(n^2)` because the quadratic term dominates its growth. A looser upper bound can also be correct. Prefer the most informative bound you can justify. [NIST Big O definition](https://www.nist.gov/dads/HTML/bigOnotation.html)

| Growth | Example | Effect of doubling n |
| --- | --- | --- |
| `O(1)` | Read one known list index | Same amount of work |
| `O(log n)` | Halve a candidate range | About one extra halving step |
| `O(n)` | Scan every item once | About twice the work |
| `O(n log n)` | Process n items across logarithmically many levels | A little more than twice the work |
| `O(n^2)` | Compare the pairs in shrinking bubble-sort passes | About four times the work |

These examples describe how work grows. Actual runtimes also depend on the input, implementation, and machine.

### Compare the implementations used here

Best case means the least work for a given input size. Worst case means the most. Average case assumes a distribution of inputs or choices. Big O can bound any of these cases.

| Algorithm | Best time | Average time | Worst time | Extra memory used by this version |
| --- | --- | --- | --- | --- |
| Bubble sort with early exit | `O(n)` | `O(n^2)` | `O(n^2)` | `O(n)` for the copied list |
| Merge sort | `O(n log n)` | `O(n log n)` | `O(n log n)` | `O(n)` peak for temporary lists and results, with `O(log n)` call depth |
| Three-group quicksort with last pivot | `O(n)` when all keys are equal | `O(n log n)` for random orders of distinct keys | `O(n^2)` on highly uneven splits | `O(n)` peak for balanced splits, up to `O(n^2)` with retained lists on uneven splits |
| Linear search | `O(1)` | `O(n)` for uniformly distributed match positions | `O(n)` | `O(1)` |
| Iterative binary search | `O(1)` | `O(log n)` for uniformly distributed match positions | `O(log n)` | `O(1)` |

The memory column counts new lists, including returned copies. Average times for bubble sort assume random orders of distinct keys. Recursive quicksort can hit Python's recursion limit on large, badly split inputs.

- Bubble sort can compare `(n - 1) + (n - 2) + ... + 1` pairs. In the early-exit best case, the first pass finds no swaps.
- Merge sort has roughly `log2(n)` split levels. Merges at each level process at most `n` values in total.
- Quicksort makes one pass per subproblem. Balanced splits give roughly logarithmic depth. Repeated splits of sizes `0` and `n - 1` can produce a quadratic sum.
- Binary search keeps at most half the remaining candidates after a miss. Searching never copies or sorts the input.

### Account for sorting before searching

Suppose a warehouse receives `q` queries against the same batch list. Repeated linear searches take up to `O(q * n)` time. Sorting once with merge sort and then using binary search takes `O(n log n + q log n)`. For one lookup on an unsorted list, linear search avoids the sorting cost. For many lookups on a list that stays fixed, reuse one sorted copy.

<!-- TODO(media): Compare probe counts and growth curves, highlighting the one-time cost of sorting. -->

## Related reading

- [Module 10 - Program Efficiency](Modul-10.md)
- [Module 11 - Searching Algorithms](Modul-11.md)
- [Week 15 - Exploratory Data Analysis](Modul-12.md)
