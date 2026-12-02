import unittest
from lab.service import status

class Readiness(unittest.TestCase):
    def test_ready(self):
        self.assertEqual(status(True), 200)
    def test_unavailable(self):
        self.assertEqual(status(False), 503)
