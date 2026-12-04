import unittest

from subnet_calc import contains, subnet_info


class TestSubnetInfo(unittest.TestCase):
    def test_slash_24(self):
        info = subnet_info("192.168.10.0/24")
        self.assertEqual(info["netmask"], "255.255.255.0")
        self.assertEqual(info["broadcast"], "192.168.10.255")
        self.assertEqual(info["usable_hosts"], 254)
        self.assertEqual(info["first_host"], "192.168.10.1")
        self.assertEqual(info["last_host"], "192.168.10.254")

    def test_host_bits_are_ignored(self):
        info = subnet_info("10.1.1.77/30")
        self.assertEqual(info["network"], "10.1.1.76")
        self.assertEqual(info["usable_hosts"], 2)

    def test_contains(self):
        self.assertTrue(contains("192.168.10.0/24", "192.168.10.200"))
        self.assertFalse(contains("192.168.10.0/24", "192.168.11.1"))


if __name__ == "__main__":
    unittest.main()
