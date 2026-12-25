import json
import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def version(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return json.load(f)["version"]


class Versions(unittest.TestCase):
    def test_npm_and_plugin_release_the_same_version(self):
        self.assertEqual(version("package.json"), version(".claude-plugin/plugin.json"))


if __name__ == "__main__":
    unittest.main()
