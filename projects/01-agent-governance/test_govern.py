import os
import tempfile
import unittest

import govern


class TestRules(unittest.TestCase):
    def setUp(self):
        # Use a fresh, empty state file so tests never touch real spending data
        self.tmp = tempfile.TemporaryDirectory()
        govern.STATE_FILE = os.path.join(self.tmp.name, "state.json")
        govern.REGISTRY_FILE = os.path.join(os.path.dirname(__file__), "registry.json")

    def tearDown(self):
        self.tmp.cleanup()

    def test_r1_unknown_agent_is_denied(self):
        decision, reason = govern.decide("bot-x", "read_data", 1)
        self.assertEqual(decision, "DENY")
        self.assertTrue(reason.startswith("R1"))

    def test_r2_action_outside_scope_is_denied(self):
        decision, reason = govern.decide("report-writer", "send_email", 1)
        self.assertEqual(decision, "DENY")
        self.assertTrue(reason.startswith("R2"))

    def test_r3_budget_exceeded_is_denied(self):
        # report-writer has a 10 EUR daily budget
        self.assertEqual(govern.decide("report-writer", "read_data", 8)[0], "ALLOW")
        decision, reason = govern.decide("report-writer", "read_data", 3)
        self.assertEqual(decision, "DENY")
        self.assertTrue(reason.startswith("R3"))

    def test_r4_high_risk_needs_human(self):
        decision, reason = govern.decide("email-sender", "send_email", 1)
        self.assertEqual(decision, "NEEDS_HUMAN")
        self.assertTrue(reason.startswith("R4"))

    def test_r4_risk_by_action_overrides_agent(self):
        # data-cleaner: read_data is rated 3 x 1 = 3 (allowed), update_database 3 x 3 = 9
        self.assertEqual(govern.decide("data-cleaner", "read_data", 1)[0], "ALLOW")
        self.assertEqual(govern.decide("data-cleaner", "update_database", 1)[0], "NEEDS_HUMAN")

    def test_low_risk_request_is_allowed(self):
        self.assertEqual(govern.decide("report-writer", "read_data", 1)[0], "ALLOW")

    def test_needs_human_does_not_spend_budget(self):
        govern.decide("email-sender", "send_email", 1)
        self.assertEqual(govern.load_state(), {})


if __name__ == "__main__":
    unittest.main()
