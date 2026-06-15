from enum import Enum 
from htmlnode import LeafNode


class TextType(Enum):
    # # Represents the supported types of inline Markdown text styles.
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"


class TextNode:
    """
    Represents an inline text chunk in a Markdown document.
    Serves as an intermediate data structure before compiling into HTML LeafNodes.
    """
    def __init__(self, text, text_type, url=None):
        # # text: The raw text content of the node (or alt text for images).
        self.text = text
        # # text_type: Member of the TextType Enum (e.g. TextType.BOLD).
        self.text_type = text_type
        # # url: Optional hyperlink URL or image source path.
        self.url = url

    def __eq__(self, other):
        # # Check if two TextNode instances are structurally identical.
        if not isinstance(other, TextNode):
            return False
        return (
            self.text == other.text
            and self.text_type == other.text_type
            and self.url == other.url
        )
    
    def __repr__(self):
        # # String representation for readable logging and debugging.
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"


def text_node_to_html_node(text_node):
    """
    The compiler bridge function: maps intermediate TextNodes to HTML LeafNodes
    based on their designated style tags.
    """
    # # Plain text maps to a tagless LeafNode.
    if text_node.text_type == TextType.TEXT:
        return LeafNode(None, text_node.text)
    
    # # Bold maps to a <b> tag LeafNode.
    if text_node.text_type == TextType.BOLD:
        return LeafNode("b", text_node.text)
    
    # # Italic maps to an <i> tag LeafNode.
    if text_node.text_type == TextType.ITALIC:
        return LeafNode("i", text_node.text)
    
    # # Inline code maps to a <code> tag LeafNode.
    if text_node.text_type == TextType.CODE:
        return LeafNode("code", text_node.text)
    
    # # Links map to an <a> tag LeafNode with an href attribute in props.
    if text_node.text_type == TextType.LINK:
        return LeafNode("a", text_node.text, {"href": text_node.url})
    
    # # Images map to an <img> tag LeafNode with src/alt attributes, and an empty value.
    if text_node.text_type == TextType.IMAGE:
        return LeafNode("img", "", {"src": text_node.url, "alt": text_node.text})
    
    # # Raise an error if we encounter an unrecognized or invalid text type.
    raise ValueError(f"Invalid text type: {text_node.text_type}")        
