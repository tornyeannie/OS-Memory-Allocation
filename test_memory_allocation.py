
import unittest

from memory_allocation import first_fit, best_fit, worst_fit


class TestMemoryAllocation(unittest.TestCase):

    def test_first_fit(self):
        blocks = [100, 500, 200, 300, 600]
        processes = [212, 417, 112, 426]

        allocation, remaining = first_fit(blocks, processes)

        self.assertEqual(allocation, [1, 4, 1, -1])
        self.assertEqual(sum(remaining), 959)

    def test_best_fit(self):
        blocks = [100, 500, 200, 300, 600]
        processes = [212, 417, 112, 426]

        allocation, remaining = best_fit(blocks, processes)

        self.assertEqual(allocation, [3, 1, 2, 4])
        self.assertEqual(sum(remaining), 533)

    def test_worst_fit(self):
        blocks = [100, 500, 200, 300, 600]
        processes = [212, 417, 112, 426]

        allocation, remaining = worst_fit(blocks, processes)

        self.assertEqual(allocation, [4, 1, 4, -1])
        self.assertEqual(sum(remaining), 959)

    def test_exact_fit(self):
        blocks = [100, 200]
        processes = [200]

        allocation, remaining = first_fit(blocks, processes)

        self.assertEqual(allocation, [1])
        self.assertEqual(remaining, [100, 0])

    def test_process_too_large(self):
        blocks = [100, 200]
        processes = [500]

        allocation, remaining = best_fit(blocks, processes)

        self.assertEqual(allocation, [-1])
        self.assertEqual(remaining, [100, 200])

    def test_empty_processes(self):
        blocks = [100, 200, 300]
        processes = []

        allocation, remaining = first_fit(blocks, processes)

        self.assertEqual(allocation, [])
        self.assertEqual(remaining, [100, 200, 300])
if __name__ == "__main__":
    unittest.main()
