import unittest
from block import block_to_block_type,BlockType

class TestBlock(unittest.TestCase):
    def test_block_paragraph(self):
        text = "just regular text"
        self.assertEqual(block_to_block_type(text),BlockType.PARAGRAPH)
        
    def test_block_heading1(self):
        text = "# a heading"
        self.assertEqual(block_to_block_type(text),BlockType.HEADING)
        
    def test_block_heading2(self):
        text = "## a heading"
        self.assertEqual(block_to_block_type(text),BlockType.HEADING)    
            
    def test_block_heading3(self):
        text = "### a heading"
        self.assertEqual(block_to_block_type(text),BlockType.HEADING)   

    def test_block_heading4(self):
        text = "#### a heading"
        self.assertEqual(block_to_block_type(text),BlockType.HEADING)   

    def test_block_heading5(self):
        text = "##### a heading"
        self.assertEqual(block_to_block_type(text),BlockType.HEADING)     

    def test_block_heading6(self):
        text = "###### a heading"
        self.assertEqual(block_to_block_type(text),BlockType.HEADING)  

    def test_block_code(self):
        text = """```
a code block
```"""
        self.assertEqual(block_to_block_type(text),BlockType.CODE)

    def test_block_unordered_list(self):
        text = """- this
- is
- an
- unordered
- list"""
        self.assertEqual(block_to_block_type(text),BlockType.UNORDERED_LIST)

    def test_block_ordered_list(self):
        text = """1. this
2. is
3. an
4. ordered
5. list"""
        self.assertEqual(block_to_block_type(text),BlockType.ORDERED_LIST)