"""Regression checks for the Personal Reality Check state selector."""
import ast
from pathlib import Path
import unittest


APP = Path(__file__).resolve().parents[1] / "app.py"


def assigned_value(tree, name):
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == name for target in node.targets
        ):
            return node.value
    raise AssertionError(f"{name} assignment not found")


class StateSelectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = ast.parse(APP.read_text(encoding="utf-8"))

    def test_kentucky_is_selectable(self):
        selector = assigned_value(self.tree, "user_state")
        self.assertEqual(ast.literal_eval(selector.args[0]), "Your State")
        self.assertIn("KY", ast.literal_eval(selector.args[1]))

    def test_kentucky_uses_existing_statewide_budget(self):
        benchmarks = ast.literal_eval(assigned_value(self.tree, "state_benchmarks"))
        locations = ast.literal_eval(assigned_value(self.tree, "LOCATION_DATA"))
        kentucky = next(row for row in locations if row["Location"] == "Kentucky (Statewide)")
        self.assertEqual(benchmarks["KY"], kentucky["Basic_Needs"])


if __name__ == "__main__":
    unittest.main()
