import unittest
from insertion_analysis import insertion_sort_stats

class TestInsertionStats(unittest.TestCase):
    def test_slide_examples(self):
        sorted_a, comps_a, shifts_a = insertion_sort_stats([4, 3, 2, 1])
        self.assertEqual(sorted_a, [1, 2, 3, 4])
        self.assertEqual(comps_a, 6)
        self.assertEqual(shifts_a, 6)

        sorted_b, comps_b, shifts_b = insertion_sort_stats([1, 2, 3, 4])
        self.assertEqual(sorted_b, [1, 2, 3, 4])
        self.assertEqual(comps_b, 3)
        self.assertEqual(shifts_b, 0)

if __name__ == '__main__':
    unittest.main()
from insertion_analysis import insertion_sort_stats

class TestInsertionStats(unittest.TestCase):
    def test_slide_examples(self):
        sorted_a, comps_a, shifts_a = insertion_sort_stats([4, 3, 2, 1])
        self.assertEqual(sorted_a, [1, 2, 3, 4])
        self.assertEqual(comps_a, 6)
        self.assertEqual(shifts_a, 6)

        sorted_b, comps_b, shifts_b = insertion_sort_stats([1, 2, 3, 4])
        self.assertEqual(sorted_b, [1, 2, 3, 4])
        self.assertEqual(comps_b, 3)
        self.assertEqual(shifts_b, 0)

if __name__ == '__main__':
    unittest.main()