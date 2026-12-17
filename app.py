import unittest

# Application logic
def add(a, b):
    return a + b

# Unit tests
class TestMathOperations(unittest.TestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

if __name__ == "__main__":
    unittest.main()
