import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        # # Verify that node attributes are correctly formatted into HTML attribute strings.
        node = HTMLNode(
            "a",
            "Google",
            props={"href": "https://www.google.com", "target": "_blank"},
        )
        self.assertEqual(
            node.props_to_html(),
            ' href="https://www.google.com" target="_blank"',
        )

    def test_props_to_html_empty(self):
        # # Verify that empty attributes dicts yield an empty string.
        node = HTMLNode("p", "hello")
        self.assertEqual(node.props_to_html(), "")

    def test_repr(self):
        # # Verify that the __repr__ string matches the required structure for logging/debugging.
        node = HTMLNode("p", "hello", props={"class": "lead"})
        self.assertEqual(
            repr(node),
            "HTMLNode(p, hello, children: None, {'class': 'lead'})",
        )

    def test_to_html_raises(self):
        # # Verify that calling to_html() on the base HTMLNode raises a NotImplementedError.
        node = HTMLNode("p", "hello")
        with self.assertRaises(NotImplementedError):
            node.to_html()

    def test_leaf_to_html_p(self):
        # # Verify that a plain LeafNode with a tag and a value compiles to valid HTML.
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_link(self):
        # # Verify that a LeafNode with attributes compiles properties into the opening tag.
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com">Click me!</a>',
        )

    def test_leaf_to_html_raw_text(self):
        # # Verify that a LeafNode with a tag of None compiles directly to raw text without brackets.
        node = LeafNode(None, "Just raw text.")
        self.assertEqual(node.to_html(), "Just raw text.")

    def test_leaf_to_html_no_val_raises(self):
        # # Verify that a LeafNode lacking a text value raises a ValueError when compiled.
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_parent_to_html_with_children(self):
        # # Verify that a ParentNode correctly evaluates and wraps its child node HTML.
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_parent_to_html_with_grandchildren(self):
        # # Verify that recursion compiles multiple layers of nested parents and leaves correctly.
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_parent_to_html_many_children(self):
        # # Verify that multiple alternating leaf types (tagged and raw text) are concatenated in sequence.
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>",
        )

    def test_parent_to_html_no_tag_raises(self):
        # # Verify that a ParentNode lacking a tag raises a ValueError when compiled.
        child = LeafNode("b", "bold")
        node = ParentNode(None, [child])
        with self.assertRaises(ValueError):
            node.to_html()

    def test_parent_to_html_no_children_raises(self):
        # # Verify that a ParentNode lacking children raises a ValueError when compiled.
        node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            node.to_html()

if __name__ == "__main__":
    unittest.main()