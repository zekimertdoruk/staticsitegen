import unittest
from extract_title import extract_title

class TestTemplate(unittest.TestCase):
    def test_extract_title(self):
        text = "# Hello World"
        self.assertEqual(extract_title(text),"Hello World")
    def test_extract_title2(self):
        text = "## Hello World"
        self.assertRaises(Exception,extract_title,text)
    def test_extract_title3(self):
        text = """
        # Hello World
# hey
"""
        self.assertEqual(extract_title(text),"Hello World")