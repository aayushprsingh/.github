import unittest
from unittest.mock import patch

import check_profile_drift as drift


def profile(*names):
    return "## Projects\n" + "\n".join(
        f"| **[Project](https://github.com/cubrid-lab/{name})** | Description |" for name in names
    )


class ProfileTests(unittest.TestCase):
    def test_distinct_repos(self):
        self.assertEqual(drift.check(profile("one", "two"), offline=True), [])

    def test_repeated_repo_in_both_modes(self):
        text = profile("one", "ONE")
        with patch.object(drift, "api", return_value=(200, {"full_name": "cubrid-lab/one"})) as api:
            with patch.object(drift, "org_public_repos", return_value=[]):
                for offline in (True, False):
                    errors = drift.check(text, offline)
                    self.assertEqual(len(errors), 1)
                    self.assertIn("line 3", errors[0])
                    self.assertIn("line 2", errors[0])
                    self.assertIn("cubrid-lab/ONE", errors[0])
            api.assert_called_once_with("repos/cubrid-lab/one")

    def test_version_and_missing_repo_checks(self):
        with patch.object(drift, "api", return_value=(404, None)):
            with patch.object(drift, "org_public_repos", return_value=[]):
                errors = drift.check(profile("missing") + " v1.2.3", offline=False)
        self.assertIn("hard-coded version", errors[0])
        self.assertIn("does not exist", errors[1])
