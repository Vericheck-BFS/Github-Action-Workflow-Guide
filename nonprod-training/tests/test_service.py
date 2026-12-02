import unittest
from service import readiness


class ReadinessTests(unittest.TestCase):
    def test_ready(self):
        self.assertEqual(readiness(True), 200)

    def test_dependency_unavailable(self):
        self.assertEqual(readiness(False), 503)
