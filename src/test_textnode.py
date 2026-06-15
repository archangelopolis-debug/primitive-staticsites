import unittest
from textnode import TextNode, TextType, text_node_to_html_node

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        # # Test that two identical BOLD TextNode objects are equal.
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_with_url(self):
        # # Test that two LINK TextNode objects with identical URLs are equal.
        node = TextNode("This is a text node", TextType.LINK, "https://www.boot.dev")
        node2 = TextNode("This is a text node", TextType.LINK, "https://www.boot.dev")
        self.assertEqual(node, node2)

    def test_not_eq_text(self):
        # # Test that BOLD TextNodes with different text contents are not equal.
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is another text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_not_eq_type(self):
        # # Test that TextNodes with identical text but different TextTypes are not equal.
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.TEXT)
        self.assertNotEqual(node, node2)

    def test_not_eq_url(self):
        # # Test that LINK TextNodes with different URLs are not equal.
        node = TextNode("This is a text node", TextType.LINK, "https://www.boot.dev")
        node2 = TextNode("This is a text node", TextType.LINK, "https://google.com")
        self.assertNotEqual(node, node2)

    def test_text_node_to_html_node_text(self):
        # # Verify that TextType.TEXT compiles to a LeafNode with no tag and raw text content.
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_text_node_to_html_node_bold(self):
        # # Verify that TextType.BOLD compiles to a LeafNode with a <b> tag and corresponding text.
        node = TextNode("Bold text", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "Bold text")

    def test_text_node_to_html_node_link(self):
        # # Verify that TextType.LINK compiles to an <a> tag LeafNode with the URL set as an href attribute.
        node = TextNode("Anchor text", TextType.LINK, "https://google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Anchor text")
        self.assertEqual(html_node.props, {"href": "https://google.com"})

    def test_text_node_to_html_node_image(self):
        # # Verify that TextType.IMAGE compiles to an <img> tag LeafNode with empty value, src URL, and alt text.
        node = TextNode("Alt text", TextType.IMAGE, "url/of/image.jpg")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "url/of/image.jpg", "alt": "Alt text"})

if __name__ == "__main__":
    unittest.main()