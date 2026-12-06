import unittest
from engine import plan, next_action, learning_action

class Tests(unittest.TestCase):
    def test_capacity(self):
        p=plan("Learn","2027-01-01",1,30,[{"minutes":20},{"minutes":20}])
        self.assertEqual(len(p["unscheduled"]),1)
    def test_silence(self):
        self.assertEqual(next_action("unconfirmed",0),"follow up")
    def test_limit(self):
        self.assertEqual(next_action("unconfirmed",2),"pause follow-ups")
    def test_blocker(self):
        self.assertEqual(next_action("blocked"),"ask about blocker and replan")
    def test_learning(self):
        self.assertEqual(learning_action(2,5),"review missed concepts and reassess")
