import unittest
from node_splitter import split_nodes_delimiter,split_nodes_image,split_nodes_link
from textnode import TextNode,TextType

class TestNodeSplitter(unittest.TestCase):
    def test_split(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(new_nodes,[
        TextNode("This is text with a ", TextType.TEXT),
        TextNode("code block", TextType.CODE),
        TextNode(" word", TextType.TEXT),
        ])

    def test_split_start(self):
        node = TextNode("**this** text starts with bolded text", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(new_nodes,[
        TextNode("this", TextType.BOLD),
        TextNode(" text starts with bolded text", TextType.TEXT),
        ])

    def test_split_multiple(self):
        node = TextNode("_this_ text has _multiple_ delimiters", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertEqual(new_nodes,[
        TextNode("this", TextType.ITALIC),
        TextNode(" text has ", TextType.TEXT),
        TextNode("multiple", TextType.ITALIC),
        TextNode(" delimiters", TextType.TEXT),
        ])

    def test_multiple_split(self):
        node1 = TextNode("_this_ is the first _node_", TextType.TEXT)
        node2 = TextNode("_this_ is the _second_ node", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node1,node2], "_", TextType.ITALIC)
        self.assertEqual(new_nodes,[
        TextNode("this", TextType.ITALIC),
        TextNode(" is the first ", TextType.TEXT),
        TextNode("node", TextType.ITALIC),
        TextNode("this", TextType.ITALIC),
        TextNode(" is the ", TextType.TEXT),
        TextNode("second", TextType.ITALIC),
        TextNode(" node", TextType.TEXT),
        ])

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_only_image(self):
        node = TextNode(
            "![this node only has an image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("this node only has an image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with a [link](https://i.imgur.com/zjjcJKZ.png) and another [second link](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second link", TextType.LINK, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )