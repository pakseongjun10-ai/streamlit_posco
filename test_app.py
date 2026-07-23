import unittest

from streamlit.testing.v1 import AppTest


class AppTestCase(unittest.TestCase):
    def test_page_renders_without_a_secret(self):
        app = AppTest.from_file("app.py").run()
        self.assertFalse(app.exception)
        self.assertTrue(app.warning)


if __name__ == "__main__":
    unittest.main()
