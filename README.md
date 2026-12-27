# Data Structures & Algorithms — Python Solutions

A curated collection of Python solutions to coding-interview problems practiced on [NeetCode](https://neetcode.io/). The repository focuses on readable implementations, explicit edge-case handling, and standard time/space complexity trade-offs.

## Repository structure

Each problem has one maintained solution under Data Structures & Algorithms/. Duplicate submission snapshots and local demo-print code have been removed from this curated view.

```text
Data Structures & Algorithms/
├── anagram-groups/
├── binary-search/
├── duplicate-integer/
├── is-anagram/
├── is-palindrome/
├── longest-consecutive-sequence/
├── max-water-container/
├── products-of-array-excluding-self/
├── search-2d-matrix/
├── three-integer-sum/
├── top-k-elements-in-list/
└── two-integer-sum-ii/
tests/
└── test_solutions.py
```

## Problem catalogue

| Problem | Main technique | Time complexity | Auxiliary space |
|---|---|---:|---:|
| Group Anagrams | Sorting + hash map | O(n · k log k) | O(n · k) |
| Binary Search | Divide and conquer | O(log n) | O(1) |
| Contains Duplicate | Hash set | O(n) average | O(n) |
| Valid Anagram | Sorting | O(n log n) | O(n) |
| Valid Palindrome | Two pointers | O(n) | O(n) |
| Longest Consecutive Sequence | Hash set | O(n) average | O(n) |
| Container With Most Water | Two pointers | O(n) | O(1) |
| Product of Array Except Self | Prefix and suffix products | O(n) | O(1) auxiliary, excluding output |
| Search a 2D Matrix | Binary search on flattened matrix | O(log(m · n)) | O(1) |
| 3Sum | Sorting + two pointers | O(n²) | O(1) auxiliary, excluding output |
| Top K Frequent Elements | Frequency counting + Counter selection | O(n + u log u) conservative bound | O(u) |
| Two Sum II | Two pointers | O(n) | O(1) |

Here, n is the input length, k is the average word length for anagram grouping, m and n are matrix dimensions, and u is the number of distinct values. Counter.most_common() is used for top-k selection; its complexity can depend on the Python implementation and number of distinct values.

## Run the tests

Requires Python 3.9 or newer. From the repository root, run:

```bash
python -m unittest discover -s tests -v
```

The tests cover normal inputs and edge cases such as empty arrays, missing targets, duplicates, and zero values.

## Notes

- Solutions use built-in generic type annotations (list[int], list[str]) and do not depend on coding-platform pre-imports.
- The algorithms are kept independent so they can be submitted to platforms that provide the expected Solution class interface.
- This is a learning/practice repository; implementations may be refined as problem-solving approaches improve.
