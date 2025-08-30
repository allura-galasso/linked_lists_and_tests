from trib import trib
import unittest

class TestTrib(unittest.TestCase):

    def test_first_ten(self):
        """Tests the first 10 numbers in the Tribonacci series"""

        solutions = {1: 0, 2: 0, 3: 1, 4: 1, 5: 2, 6: 4, 7: 7, 8: 13, 9: 24, 10: 44}
        
        for k in solutions:
            self.assertEqual(trib(k), solutions[k])

    def test_large_value(self):
        """Tests that trib(100) returns the correct large number"""

        self.assertEqual(trib(100), 28992087708416717612934417)

if __name__ == "__main__":
    unittest.main()
