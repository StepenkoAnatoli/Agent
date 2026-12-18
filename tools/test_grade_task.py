import unittest
if __package__:
    from .grade_task import grade
else:
    from grade_task import grade


class Grade(unittest.TestCase):
    def test_contract(self):
        c=dict(task="x",criteria=["passing tests"],cap_cents=0,attempts=1)
        r=dict(task="x",attempt=1,cents=0,verified={"passing tests":"run/23"})
        self.assertEqual(grade(c,[]),"needs review")
        self.assertEqual(grade(c,[r]),"accepted")
        self.assertEqual(grade(c,[dict(r,cents=1)]),"stop")
        self.assertEqual(grade(c,[dict(r,verified={})]),"stop")
        with self.assertRaises(ValueError):
            grade(c,[r,r])
