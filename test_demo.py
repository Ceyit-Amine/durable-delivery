import unittest
import demo


class Acceptance(unittest.TestCase):
    def test_recovery(self):
        self.assertEqual(demo.asyncio.run(demo.recover()), (3, 3))
