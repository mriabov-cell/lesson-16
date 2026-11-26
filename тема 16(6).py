import unittest

def calculate_penalty(days_overdue: int) -> int:
    return days_overdue * 100 if days_overdue > 0 else 0

class TestLibraryRules(unittest.TestCase):
    def test_no_overdue(self):
        self.assertEqual(calculate_penalty(0), 0)

    def test_six_days_overdue(self):
        self.assertEqual(calculate_penalty(6), 600)