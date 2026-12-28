import unittest
from schema_check import validate


class SchemaCheckTests(unittest.TestCase):
    def test_valid_and_invalid(self):
        schema = {
            "type": "object",
            "required": ["ok", "count"],
            "additionalProperties": False,
            "properties": {"ok": {"type": "boolean"}, "count": {"type": "integer"}},
        }
        self.assertEqual(validate({"ok": True, "count": 3}, schema), [])
        self.assertTrue(len(validate({"ok": True, "count": True, "extra": 1}, schema)) >= 2)


if __name__ == "__main__":
    unittest.main()
