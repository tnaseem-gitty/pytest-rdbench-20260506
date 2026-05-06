import unittest

class MyTestCase(unittest.TestCase):
    def setUp(self):
        # Intentional error to demonstrate the issue
        raise NameError("xxx")
    @unittest.skip("hello")
    def test_one(self):
        pass
    def tearDown(self):
        # Intentional error to demonstrate the issue
        raise NameError("xxx")
