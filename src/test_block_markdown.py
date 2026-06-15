import unittest
from block_markdown import markdown_to_blocks, BlockType, block_to_block_type, markdown_to_html_node, extract_title

class TestBlockMarkdown(unittest.TestCase):
    def test_markdown_to_blocks(self):
        # # Test parsing a standard Markdown document containing a paragraph,
        # # another paragraph with internal newlines, and an unordered list.
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_excessive_newlines(self):
        # # Verify that extra blank lines between blocks are filtered out
        # # and do not produce empty string blocks in the output.
        md = """
This is block 1



This is block 2
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is block 1",
                "This is block 2",
            ],
        )

    def test_block_to_block_type_heading(self):
        # # Verify heading levels from H1 to H6 match BlockType.HEADING.
        self.assertEqual(block_to_block_type("# Heading 1"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("### Heading 3"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### Heading 6"), BlockType.HEADING)
        # # An invalid heading (missing space after hash) should fallback to a paragraph.
        self.assertEqual(block_to_block_type("#invalid"), BlockType.PARAGRAPH)

    def test_block_to_block_type_code(self):
        # # Verify multiline code blocks enclosed in backticks match BlockType.CODE.
        code_block = "```\nprint('hello')\n```"
        self.assertEqual(block_to_block_type(code_block), BlockType.CODE)

    def test_block_to_block_type_quote(self):
        # # Verify multi-line quotes (where every line begins with '>') match BlockType.QUOTE.
        quote = "> First line of quote\n> Second line of quote"
        self.assertEqual(block_to_block_type(quote), BlockType.QUOTE)
        # # If any line lacks the '>' character, it must fallback to a paragraph.
        invalid_quote = "> First line\nSecond line"
        self.assertEqual(block_to_block_type(invalid_quote), BlockType.PARAGRAPH)

    def test_block_to_block_type_unordered_list(self):
        # # Verify list structures (every line starting with '- ') match BlockType.UNORDERED_LIST.
        ul_dash = "- Item 1\n- Item 2"
        self.assertEqual(block_to_block_type(ul_dash), BlockType.UNORDERED_LIST)
        ul_star = "* Item 1\n* Item 2"
        self.assertEqual(block_to_block_type(ul_star), BlockType.UNORDERED_LIST)
        # # Missing spaces after list delimiters should fallback to paragraphs.
        invalid_ul = "-Item 1\n- Item 2"
        self.assertEqual(block_to_block_type(invalid_ul), BlockType.PARAGRAPH)

    def test_block_to_block_type_ordered_list(self):
        # # Verify numbered lists (incrementing from 1) match BlockType.ORDERED_LIST.
        ol = "1. First\n2. Second\n3. Third"
        self.assertEqual(block_to_block_type(ol), BlockType.ORDERED_LIST)
        # # If list numbers do not start at 1, it must fallback to a paragraph.
        invalid_ol_start = "2. First\n3. Second"
        self.assertEqual(block_to_block_type(invalid_ol_start), BlockType.PARAGRAPH)
        # # If list numbers do not increment sequentially, it must fallback to a paragraph.
        invalid_ol_seq = "1. First\n3. Second"
        self.assertEqual(block_to_block_type(invalid_ol_seq), BlockType.PARAGRAPH)

    def test_block_to_block_type_paragraph(self):
        # # Verify normal paragraphs match BlockType.PARAGRAPH.
        paragraph = "This is just a regular paragraph of text."
        self.assertEqual(block_to_block_type(paragraph), BlockType.PARAGRAPH)

    def test_paragraphs(self):
        # # Test markdown_to_html_node with basic paragraph structures, ensuring inline styles like bold/italic are parsed.
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        # # Test markdown_to_html_node with multiline code block, validating that no inline processing occurs inside it.
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings(self):
        # # Test converting markdown headings (h1, h2, h3) with nested inline nodes to HTML elements.
        md = """
# Heading 1 with **bold**

## Heading 2 with _italic_

### Heading 3
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Heading 1 with <b>bold</b></h1><h2>Heading 2 with <i>italic</i></h2><h3>Heading 3</h3></div>",
        )

    def test_blockquote(self):
        # # Test converting a multiline markdown blockquote to a blockquote HTML element with nested child nodes.
        md = """
> This is a quote block.
> It spans multiple lines.
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a quote block. It spans multiple lines.</blockquote></div>",
        )

    def test_unordered_list(self):
        # # Test converting an unordered list block containing multiple bullet points with inline styles to HTML.
        md = """
- Item 1 with **bold**
- Item 2 with _italic_
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>Item 1 with <b>bold</b></li><li>Item 2 with <i>italic</i></li></ul></div>",
        )

    def test_ordered_list(self):
        # # Test converting an ordered list block with sequential numbers and inline markdown to HTML list items.
        md = """
1. First item
2. Second item with **bold**
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>First item</li><li>Second item with <b>bold</b></li></ol></div>",
        )

    def test_extract_title(self):
        # # Test extract_title with standard H1 Markdown heading.
        md = "# Tolkien Fan Club\n\nSome introductory text."
        title = extract_title(md)
        self.assertEqual(title, "Tolkien Fan Club")

    def test_extract_title_with_extra_whitespace(self):
        # # Test extract_title handles leading/trailing spaces inside the H1 line correctly.
        md = "#    Tolkien Fan Club   \n\nSome introductory text."
        title = extract_title(md)
        self.assertEqual(title, "Tolkien Fan Club")

    def test_extract_title_error(self):
        # # Test extract_title raises an Exception if no H1 heading exists in the markdown.
        md = "## Sub-heading without main heading"
        with self.assertRaises(Exception):
            extract_title(md)

if __name__ == "__main__" :
    unittest.main()
