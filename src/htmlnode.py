class HTMLNode:
    """
    Represents a node in an HTML document tree (DOM).
    This is the base class for building tag structures.
    """
    def __init__(self, tag=None, value=None, children=None, props=None):
        # # tag: HTML tag name (e.g. "p", "a", "div"). None represents raw text.
        self.tag = tag
        # # value: The text content inside the tag (for LeafNodes).
        self.value = value
        # # children: A list of HTMLNode objects nested inside this node.
        self.children = children
        # # props: Dictionary of attributes (e.g. {"href": "url", "class": "btn"}).
        self.props = props

    def to_html(self):
        # # Base class doesn't implement tag rendering; child classes override this.
        raise NotImplementedError("to_html method not implemented")

    def props_to_html(self):
        # # Convert the attributes dictionary into a single HTML attribute string.
        # # e.g. {"href": "https://google.com"} becomes ' href="https://google.com"'
        if not self.props:
            return ""
        props_list = []
        for key, val in self.props.items():
            props_list.append(f'{key}="{val}"')
        return " " + " ".join(props_list)

    def __repr__(self):
        # # Dunder method to provide a readable debug printout of the node.
        return f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})"


class LeafNode(HTMLNode):
    """
    A LeafNode represents a single HTML tag with no children (e.g. <p>Hello</p> or raw text).
    """
    def __init__(self, tag, value, props=None):
        # # LeafNode does not allow children, so children is hardcoded to None.
        super().__init__(tag, value, None, props)

    def to_html(self):
        # # Leaf nodes must have a text value.
        if self.value is None:
            raise ValueError("Invalid HTML: leaf node must have a value")
        # # If tag is None, render the value as raw, unescaped text.
        if self.tag is None:
            return self.value
        # # Render opening tag with attributes, value, and closing tag.
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"
    

class ParentNode(HTMLNode):
    """
    A ParentNode handles nesting other HTMLNode objects inside it.
    It recurses down the tree to compile the final HTML string.
    """
    def __init__(self, tag, children, props=None):
        # # ParentNodes cannot have a direct text value; they only have child nodes.
        super().__init__(tag, None, children, props)

    def to_html(self):
        # # Validation checks: parent nodes must have a tag and child nodes.
        if self.tag is None:
            raise ValueError("Invalid HTML: parent node must have a tag")
        if self.children is None:
            raise ValueError("Invalid HTML: parent node must have children")

        # # Recursively call to_html() on all children to build the inner HTML.
        children_html = ""
        for child in self.children:
            children_html += child.to_html()

        # # Wrap child HTML inside this parent's opening and closing tags.
        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"
