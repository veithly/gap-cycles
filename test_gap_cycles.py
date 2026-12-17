import itertools
import random
import unittest

from gap_cycles import repeated_gaps


class GapTests(unittest.TestCase):
    def check(self, xs):
        groups, lost = repeated_gaps(xs)
        flat = list(lost)
        for group in groups:
            self.assertGreaterEqual(len(group), 2)
            self.assertTrue(all(x < y for x, y in group))
            self.assertEqual(len({y-x for x, y in group}), 1)
            flat.extend(z for pair in group for z in pair)
        self.assertEqual(sorted(flat), sorted(xs))
        self.assertEqual(repeated_gaps(reversed(xs)), (groups, lost))
        return groups, lost

    def test_empty(self):
        self.assertEqual(self.check([]), ((), ()))

    def test_odd(self):
        self.assertEqual(self.check([0, 3, 7, 10, 20])[1], (20,))

    def test_rewire(self):
        xs = [0, 1, 10, 11, 20, 21, 27, 28, 35, 36, 50, 60]
        self.assertFalse(self.check(xs)[1])

    def test_huge(self):
        self.check([x*(1 << 512) for x in (-10, -9, -3, -2)])

    def test_exhaustive(self):
        for k in range(11):
            for data in itertools.combinations(range(10), k):
                self.check(data)

    def test_random(self):
        rng = random.Random(61)
        for _ in range(200):
            self.check(rng.sample(range(-100, 100), rng.randrange(100)))

    def test_invalid(self):
        for entry in (None, True, 1.0):
            with self.assertRaises(TypeError):
                repeated_gaps([entry])
        with self.assertRaises(ValueError):
            repeated_gaps([1, 1])


if __name__ == "__main__":
    unittest.main()
