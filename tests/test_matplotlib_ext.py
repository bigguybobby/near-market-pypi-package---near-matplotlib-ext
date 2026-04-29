import unittest
from near_matplotlib_ext import normalize_balance_series, normalize_gas_series

class MatplotlibExtTests(unittest.TestCase):
    def test_gas_to_tgas(self):
        rows = normalize_gas_series([{"method": "call", "gas_burnt": 25000000000000}])
        self.assertEqual(rows[0]["tgas"], 25.0)

    def test_yocto_to_near(self):
        rows = normalize_balance_series([{"account_id": "a.near", "amount": "1000000000000000000000000"}])
        self.assertEqual(rows[0]["near"], 1.0)

if __name__ == "__main__":
    unittest.main()
