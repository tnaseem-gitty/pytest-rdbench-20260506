import unittest

@unittest.skip("hello")
class MyTestCase(unittest.TestCase):
    def setUp(self):
        "xxx"  # This line will raise a NameError when executed
    def test_one(self):
        pass
    def tearDown(self):
        "xxx"  # This line will raise a NameError when executed
