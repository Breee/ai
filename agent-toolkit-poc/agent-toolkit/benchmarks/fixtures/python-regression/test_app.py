import unittest
from app import clamp
class ClampTest(unittest.TestCase):
    def test_bounds(self):
        for x,y in [(-1,0),(2,2),(6,5)]:
            self.assertEqual(clamp(x,0,5),y)
