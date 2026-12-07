import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(core.lcm_collision_minutes(15, 20), 60)
if __name__=='__main__': unittest.main()
