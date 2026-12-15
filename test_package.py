import unittest
from linux_system_observer import cpu_percent, classify

class PackageTests(unittest.TestCase):
    def test_import(self):
        self.assertEqual(cpu_percent((100, 70), (200, 130)), 40.0)
        self.assertEqual(classify({"cpu_percent": 40.0}, 85), {"cpu_percent": "ok"})
