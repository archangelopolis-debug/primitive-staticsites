import re
from textnode import TextNode, TextType


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    """
    Splits TextNode objects of type TextType.TEXT into multiple nodes based on
    a given inline delimiter (e.g. '**' for bold, '_' for italic, '`' for code).
    """
    new_nodes = []
    for old_node in old_nodes:
        # # Pass through already-styled nodes unaltered to prevent double-processing.
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        split_nodes = []
        # # Split the string on every instance of the delimiter.
        parts = old_node.text.split(delimiter)
        
        # # Properly balanced delimiters should yield an odd number of split sections.
        # # An even number indicates an unclosed matching tag (syntax error).
        if len(parts) % 2 == 0:
            raise ValueError(f"Invalid Markdown syntax: unmatched delimiter '{delimiter}' found")

        # # Loop through the split sections.
        # # Even indices represent outside plain text; odd indices represent formatted text.
        for i, part in enumerate(parts):
            if part == "":
                continue
            if i % 2 == 0:
                split_nodes.append(TextNode(part, TextType.TEXT))
            else:
                split_nodes.append(TextNode(part, text_type))
        new_nodes.extend(split_nodes)
    return new_nodes


def extract_markdown_images(text):
    """
    Uses regular expressions to extract image markdown syntax.
    Returns a list of tuples: [(alt_text, url)]
    """
    # # matches: ![alt](url)
    # # Group 1: alt text (anything except brackets)
    # # Group 2: url (anything except parentheses)
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)


def extract_markdown_links(text):
    """
    Uses regular expressions to extract hyperlink markdown syntax.
    Returns a list of tuples: [(anchor_text, url)]
    """
    # # matches: [text](url)
    # # (?<!!) is a negative lookbehind asserting the bracket is NOT preceded by '!' (which would be an image)
    # # Group 1: anchor text (anything except brackets)
    # # Group 2: url (anything except parentheses)
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)


def split_nodes_image(old_nodes):
    """
    Splits TextNodes containing inline markdown images into separate nodes.
    """
    new_nodes = []
    for old_node in old_nodes:
        # # Skip already formatted nodes.
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        # # Extract all images from the text block.
        images = extract_markdown_images(original_text)
        # # If no images exist, keep the node as-is.
        if len(images) == 0:
            new_nodes.append(old_node)
            continue
        # # Sequentially split on the first image match and consume the remaining text.
        for image_alt, image_link in images:
            sections = original_text.split(f"![{image_alt}]({image_link})", 1)
            if len(sections) != 2:
                raise ValueError("Invalid markdown, image section not found")
            # # Add the text section leading up to the image (if not empty).
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            # # Add the new image node.
            new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))
            # # Set the remainder of the text to be split in the next loops.
            original_text = sections[1]
        # # Add any remaining trailing text after the final image.
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes


def split_nodes_link(old_nodes):
    """
    Splits TextNodes containing inline markdown links into separate nodes.
    """
    new_nodes = []
    for old_node in old_nodes:
        # # Skip already formatted nodes.
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        # # Extract all links from the text block.
        links = extract_markdown_links(original_text)
        # # If no links exist, keep the node as-is.
        if len(links) == 0:
            new_nodes.append(old_node)
            continue
        # # Sequentially split on the first link match and consume the remaining text.
        for link_text, link_url in links:
            sections = original_text.split(f"[{link_text}]({link_url})", 1)
            if len(sections) != 2:
                raise ValueError("Invalid markdown, link section not found")
            # # Add the text section leading up to the link (if not empty).
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            # # Add the new link node.
            new_nodes.append(TextNode(link_text, TextType.LINK, link_url))
            # # Set the remainder of the text to be split in the next loops.
            original_text = sections[1]
        # # Add any remaining trailing text after the final link.
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes


def text_to_textnodes(text):
    """
    Main parser entry point for inline text: converts a raw Markdown string
    into a structured list of TextNode objects by sequentially splitting
    on images, links, bold, italic, and code delimiters.
    """
    # # Start with a single TextNode containing the entire raw text.
    nodes = [TextNode(text, TextType.TEXT)]
    
    # # 1. Split on images first to isolate image URLs and alt texts.
    nodes = split_nodes_image(nodes)
    
    # # 2. Split on links next to isolate anchor texts and URLs.
    nodes = split_nodes_link(nodes)
    
    # # 3. Split on bold delimiters (double asterisks '**').
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    
    # # 4. Split on italic delimiters (single underscores '_').
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    
    # # 5. Split on code block delimiters (backticks '`').
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    
    return nodes
