import unittest
from observer import cpu_counters, cpu_percent, memory_percent, classify


class ObserverTests(unittest.TestCase):
    def test_guest_not_double_counted(self):
        self.assertEqual(cpu_counters('cpu 10 2 3 40 5 1 1 0 7 0\n'), (62,45))
    def test_cpu_delta(self):
        self.assertEqual(cpu_percent((100,70),(200,130)),40.0)
    def test_cpu_invalid(self):
        self.assertIsNone(cpu_percent((100,70),(100,70)))
        self.assertIsNone(cpu_percent((100,70),(110,90)))
    def test_memory(self):
        self.assertEqual(memory_percent('MemTotal: 1000 kB\nMemAvailable: 250 kB\n'),75.0)
    def test_missing_memory(self):
        self.assertIsNone(memory_percent('MemTotal: 1000 kB\n'))
    def test_malformed_memory(self):
        samples = [
            'MemTotal: 1000 kB\nMemAvailable:\n',
            'MemTotal: 1000 kB\nMemAvailable: invalid kB\n',
            'MemTotal: 1000 kB\nMemAvailable: 250 MB\n',
            'MemTotal: 1000 kB\nMemAvailable: 250 kB\nMemAvailable: 500 kB\n',
            'MemTotal: 1000 kB\nMemAvailable: -1 kB\n',
            'MemTotal: 1000 kB\nMemAvailable: 1001 kB\n',
        ]
        for sample in samples:
            with self.subTest(sample=sample):
                self.assertIsNone(memory_percent(sample))

    def test_threshold(self):
        self.assertEqual(classify({'a':85,'b':84,'c':None},85),
                         {'a':'warning','b':'ok','c':'unknown'})


if __name__ == '__main__':
    unittest.main()
