# Automated Testing for ABAC System

import unittest

from users import get_user
from data import get_table
from policies import evaluate_access


class TestABAC(unittest.TestCase):

    def setUp(self):
        self.environment = {"purpose": "analytics"}

    # Test 1: Analyst can read sales data
    def test_analyst_sales_access(self):
        result, reason = evaluate_access(
            get_user("analyst_01"),
            get_table("sales_data"),
            "read",
            self.environment
        )
        self.assertTrue(result)

    # Test 2: Analyst cannot read customer data
    def test_analyst_customer_denied(self):
        result, reason = evaluate_access(
            get_user("analyst_01"),
            get_table("customer_data"),
            "read",
            self.environment
        )
        self.assertFalse(result)

    # Test 3: Manager can read customer data
    def test_manager_customer_access(self):
        result, reason = evaluate_access(
            get_user("manager_01"),
            get_table("customer_data"),
            "read",
            self.environment
        )
        self.assertTrue(result)

    # Test 4: Partner can read employee data
    def test_partner_employee_access(self):
        result, reason = evaluate_access(
            get_user("partner_01"),
            get_table("employee_data"),
            "read",
            self.environment
        )
        self.assertTrue(result)

    # Test 5: Delete action must be denied
    def test_delete_denied(self):
        result, reason = evaluate_access(
            get_user("analyst_01"),
            get_table("sales_data"),
            "delete",
            self.environment
        )
        self.assertFalse(result)

    # Test 6: Cross-tenant access must be denied
    def test_cross_tenant_denied(self):
        result, reason = evaluate_access(
            get_user("analyst_01"),
            get_table("employee_data"),
            "read",
            self.environment
        )
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main(verbosity=2)
