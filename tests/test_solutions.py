import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOLUTIONS = ROOT / "Data Structures & Algorithms"


def load_solution(folder: str, filename: str):
    path = SOLUTIONS / folder / filename
    spec = importlib.util.spec_from_file_location(folder.replace("-", "_"), path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()


class SolutionTests(unittest.TestCase):
    def test_group_anagrams(self):
        solution = load_solution("anagram-groups", "submission-0.py")
        result = solution.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
        self.assertEqual({frozenset(group) for group in result}, {
            frozenset({"eat", "tea", "ate"}),
            frozenset({"tan", "nat"}),
            frozenset({"bat"}),
        })
        self.assertEqual(solution.groupAnagrams([]), [])

    def test_binary_search(self):
        solution = load_solution("binary-search", "submission-0.py")
        self.assertEqual(solution.search([-1, 0, 3, 5, 9, 12], 9), 4)
        self.assertEqual(solution.search([-1, 0, 3, 5, 9, 12], 2), -1)
        self.assertEqual(solution.search([], 1), -1)

    def test_duplicate_integer(self):
        solution = load_solution("duplicate-integer", "submission-2.py")
        self.assertTrue(solution.hasDuplicate([1, 2, 3, 1]))
        self.assertFalse(solution.hasDuplicate([]))

    def test_is_anagram(self):
        solution = load_solution("is-anagram", "submission-0.py")
        self.assertTrue(solution.isAnagram("anagram", "nagaram"))
        self.assertFalse(solution.isAnagram("rat", "car"))

    def test_is_palindrome(self):
        solution = load_solution("is-palindrome", "submission-4.py")
        self.assertTrue(solution.isPalindrome("A man, a plan, a canal: Panama"))
        self.assertTrue(solution.isPalindrome("   "))
        self.assertFalse(solution.isPalindrome("race a car"))

    def test_longest_consecutive(self):
        solution = load_solution("longest-consecutive-sequence", "submission-3.py")
        self.assertEqual(solution.longestConsecutive([100, 4, 200, 1, 3, 2]), 4)
        self.assertEqual(solution.longestConsecutive([]), 0)
        self.assertEqual(solution.longestConsecutive([1, 2, 0, 1]), 3)

    def test_max_water_container(self):
        solution = load_solution("max-water-container", "submission-0.py")
        self.assertEqual(solution.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49)
        self.assertEqual(solution.maxArea([]), 0)

    def test_product_except_self(self):
        solution = load_solution("products-of-array-excluding-self", "submission-1.py")
        self.assertEqual(solution.productExceptSelf([1, 2, 3, 4]), [24, 12, 8, 6])
        self.assertEqual(solution.productExceptSelf([-1, 1, 0, -3, 3]), [0, 0, 9, 0, 0])

    def test_search_matrix(self):
        solution = load_solution("search-2d-matrix", "submission-4.py")
        matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
        self.assertTrue(solution.searchMatrix(matrix, 3))
        self.assertFalse(solution.searchMatrix(matrix, 13))
        self.assertFalse(solution.searchMatrix([], 1))

    def test_three_sum(self):
        solution = load_solution("three-integer-sum", "submission-1.py")
        actual = {tuple(values) for values in solution.threeSum([-1, 0, 1, 2, -1, -4])}
        self.assertEqual(actual, {(-1, -1, 2), (-1, 0, 1)})
        self.assertEqual(solution.threeSum([]), [])

    def test_top_k_frequent(self):
        solution = load_solution("top-k-elements-in-list", "submission-0.py")
        self.assertEqual(set(solution.topKFrequent([1, 1, 1, 2, 2, 3], 2)), {1, 2})
        self.assertEqual(solution.topKFrequent([], 0), [])

    def test_two_sum_ii(self):
        solution = load_solution("two-integer-sum-ii", "submission-1.py")
        self.assertEqual(solution.twoSum([2, 7, 11, 15], 9), [1, 2])
        self.assertEqual(solution.twoSum([-1, 0], -1), [1, 2])


if __name__ == "__main__":
    unittest.main()
