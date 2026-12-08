import unittest
from scienceloop import make_worlds, run_policy, greedy, adaptive

class Tests(unittest.TestCase):
    def test_population(self): self.assertEqual(len(make_worlds(1,2)),6)
    def test_deterministic(self):
        w=make_worlds(2,1)[0]
        self.assertEqual(run_policy(w,14,adaptive),run_policy(w,14,adaptive))
    def test_budget(self):
        for policy in (greedy,adaptive):
            for b in (3,6,10,14): self.assertLessEqual(run_policy(make_worlds(3,1)[0],b,policy)["spent"],b)

if __name__=="__main__": unittest.main()
