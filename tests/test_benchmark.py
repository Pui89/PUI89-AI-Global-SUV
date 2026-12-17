import unittest
from benchmark import generate_cases, evaluate

class SyntheticBenchmarkTests(unittest.TestCase):
    def test_500_cases_and_all_invariants(self):
        result=evaluate(generate_cases(n=100))
        self.assertEqual(result["scenario_count"],500)
        self.assertTrue(result["pass"])
        self.assertEqual(set(result["per_package"].values()),{100})
    def test_reproducible_generation(self):
        self.assertEqual(generate_cases(seed=123,n=3),generate_cases(seed=123,n=3))
    def test_seed_changes_scenarios(self):
        self.assertNotEqual(generate_cases(seed=1,n=2),generate_cases(seed=2,n=2))
    def test_package_balance(self):
        result=evaluate(generate_cases(n=7))
        self.assertEqual(set(result["per_package"].values()),{7})
    def test_manifest_seed_matches_generator_seed(self):
        cases=generate_cases(seed=42,n=1)
        self.assertTrue(all(c["manifest"]["seed"]==42 for c in cases))

if __name__=="__main__": unittest.main()
