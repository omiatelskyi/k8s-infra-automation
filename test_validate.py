import unittest, os, sys, pathlib
sys.path.insert(0, os.path.dirname(__file__))
from validate_manifests import validate_dir, validate_text, validate_all
class TestValidate(unittest.TestCase):
    def test_shipped_manifests_pass(self):
        results = validate_dir(pathlib.Path(__file__).parent/"manifests")
        self.assertEqual(len(results), 6)
        for name, problems in results.items(): self.assertEqual(problems, [], f"{name}: {problems}")
    def test_missing_limits_flagged(self):
        text = "apiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: x\n"
        self.assertTrue(any("limits" in p for p in validate_text(text)))
    def test_kind_detection(self):
        self.assertTrue(validate_text("kind: Service\n"))
if __name__=="__main__": unittest.main()

class TestValidateAdvanced(unittest.TestCase):
    def test_all_manifests_including_extras(self):
        import pathlib
        results=validate_all(pathlib.Path(__file__).parent/"manifests")
        self.assertGreaterEqual(len(results), 6)
        for name, problems in results.items(): self.assertEqual(problems, [], f"{name}: {problems}")
