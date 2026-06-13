import unittest

class CustomerTest(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_get_customers(self):
        response = self.client.get("/customers")
        self.assertEqual(response.status_code, 200)