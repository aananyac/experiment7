import unittest

# Application logic
def add(a, b):
    return a + b

# Unit tests
class TestMathOperations(unittest.TestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(add(3, 3), 6)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-1, -4), -5)


if __name__ == "__main__":
    unittest.main()
