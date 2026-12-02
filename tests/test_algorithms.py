import unittest

from src.sorting import merge_sort
from src.models import Parcel


class TestAlgorithms(unittest.TestCase):

    def test_merge_sort_empty_list(self):
        self.assertEqual(merge_sort([]), [])

    def test_merge_sort_single_element(self):
        parcel = Parcel("P101", 1, 5, 100, 1, 5)
        self.assertEqual(merge_sort([parcel]), [parcel])

    def test_merge_sort_priority(self):
        p1 = Parcel("P101", 1, 5, 100, 2, 5)
        p2 = Parcel("P102", 2, 4, 80, 1, 5)
        p3 = Parcel("P103", 3, 6, 120, 1, 3)

        result = merge_sort([p1, p2, p3])

        self.assertEqual(
            [p.parcel_id for p in result],
            ["P103", "P102", "P101"]
        )

    def test_merge_sort_value(self):
        p1 = Parcel("P101", 1, 5, 100, 1, 5)
        p2 = Parcel("P102", 2, 4, 150, 1, 5)

        result = merge_sort([p1, p2])

        self.assertEqual(
            [p.parcel_id for p in result],
            ["P102", "P101"]
        )


if __name__ == "__main__":
    unittest.main()