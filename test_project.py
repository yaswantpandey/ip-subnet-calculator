import unittest

import main as ip


class ProjectTests(unittest.TestCase):
    def test_09_address(self):
        self.assertEqual(ip.describe("10.0.0.1/24")["total_addresses"], 256)
        self.assertEqual(ip.describe("::1")["version"], 6)
        with self.assertRaises(ValueError):
            ip.describe("bad")
