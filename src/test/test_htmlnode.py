import unittest
from htmlnode import HTMLNode,LeafNode,ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        htmlnode1 = HTMLNode("p","atmis yedi six seven")
        htmlnode2 = HTMLNode("p","atmis yedi six seven",[htmlnode1])
        htmlnode3 = HTMLNode("p","atmis yedi six seven",props={"url":"647","other":"somethingelse"})
        self.assertEqual(htmlnode1.props_to_html(),"")
        self.assertEqual(htmlnode2.props_to_html(),"")
        self.assertEqual(htmlnode3.props_to_html()," url=\"647\" other=\"somethingelse\"")

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        node2 = LeafNode(None, "Hello, world!")
        node3 = LeafNode("p", "Hello, world!",{"url":"bruh.ai"})
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
        self.assertEqual(node2.to_html(), "Hello, world!")
        self.assertEqual(node3.to_html(), "<p url=\"bruh.ai\">Hello, world!</p>")
    
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
    def test_to_html_with_multiple_children(self):
        child_node1 = LeafNode("span", "child1")
        child_node2 = LeafNode("idk", "child2")
        child_node3 = LeafNode("lol", "child3")
        parent_node = ParentNode("div", [child_node1,child_node2,child_node3])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span>child1</span><idk>child2</idk><lol>child3</lol></div>",
        )

    def test_to_html_with_no_children(self):
        parent_node = ParentNode("div", [])
        self.assertRaises(ValueError,parent_node.to_html)

    def test_to_html_with_properties(self):
        child_node1 = LeafNode("span", "child1")
        child_node2 = LeafNode("idk", "child2")
        child_node3 = LeafNode("lol", "child3")
        parent_node = ParentNode("div", [child_node1,child_node2,child_node3], {"url":"uncreative.com"})
        self.assertEqual(
            parent_node.to_html(),
            "<div url=\"uncreative.com\"><span>child1</span><idk>child2</idk><lol>child3</lol></div>",
        )


if __name__ == "__main__":
    unittest.main()