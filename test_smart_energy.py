import unittest

from feature_4 import calculate_energy_financials


class TestEnergyFinancials(unittest.TestCase):
    """Unit tests for calculate_energy_financials — SRS Section 3.5."""

    def test_empty_devices_list(self):
        """Empty list must return (0.0, 0.0, 0.0) safely. (SRS: test_empty_devices_list)"""
        result = calculate_energy_financials([])
        self.assertEqual(result, (0.0, 0.0, 0.0))

    def test_financials_with_discount(self):
        """Total >= 50,000 kWh must apply 3% discount. (SRS: test_financials_with_discount)"""
        # 30,000 + 25,000 = 55,000 kWh → discount 3%
        devices = [
            {"id": "M01", "location": "Zone A", "old_index": 0,      "new_index": 30000, "status": "Normal"},
            {"id": "M02", "location": "Zone B", "old_index": 10000,  "new_index": 35000, "status": "Normal"},
        ]
        tong_kwh, chiet_khau, tong_tien = calculate_energy_financials(devices)

        self.assertAlmostEqual(tong_kwh, 55000.0)
        self.assertAlmostEqual(chiet_khau, 0.03)

        expected_cost = 55000 * 3000 * (1 - 0.03)
        self.assertAlmostEqual(tong_tien, expected_cost)

    def test_financials_no_discount(self):
        """Total < 50,000 kWh must return 0% discount. (SRS: test_financials_no_discount)"""
        # 10,000 + 15,000 = 25,000 kWh → no discount
        devices = [
            {"id": "M03", "location": "Zone C", "old_index": 5000,  "new_index": 15000, "status": "Normal"},
            {"id": "M04", "location": "Zone D", "old_index": 2000,  "new_index": 19000, "status": "Normal"},
        ]
        tong_kwh, chiet_khau, tong_tien = calculate_energy_financials(devices)

        self.assertAlmostEqual(tong_kwh, 27000.0)
        self.assertAlmostEqual(chiet_khau, 0.0)

        expected_cost = 27000 * 3000 * 1.0
        self.assertAlmostEqual(tong_tien, expected_cost)


if __name__ == "__main__":
    unittest.main()
