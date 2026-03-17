#!/usr/bin/env python3
"""
HTML to Markdown Converter - Converts HTML content to markdown.
"""

import re
from html.parser import HTMLParser
from typing import List, Tuple


class HTMLToMarkdownParser(HTMLParser):
    """Custom HTML parser that converts to markdown."""

    def __init__(self):
        super().__init__()
        self.markdown: List[str] = []
        self.tag_stack: List[str] = []
        self.current_text: List[str] = []
        self.list_depth = 0
        self.in_code = False

    def handle_starttag(self, tag: str, attrs):
        """Handle opening tags."""
        self._flush_text()

        if tag in ('p', 'div'):
            pass  # Will be handled as paragraph

        elif tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            level = int(tag[1])
            self.markdown.append(f"{'#' * level} ")
            self.tag_stack.append(tag)

        elif tag in ('strong', 'b'):
            self.current_text.append('**')
            self.tag_stack.append(tag)

        elif tag in ('em', 'i'):
            self.current_text.append('*')
            self.tag_stack.append(tag)

        elif tag == 'code':
            self.current_text.append('`')
            self.in_code = True
            self.tag_stack.append(tag)

        elif tag == 'pre':
            self.markdown.append('\n```\n')
            self.tag_stack.append(tag)

        elif tag == 'a':
            url = ''
            for attr, value in attrs:
                if attr == 'href':
                    url = value
                    break
            self.current_text.append('[')
            self.tag_stack.append(('a', url))

        elif tag == 'img':
            alt = ''
            src = ''
            for attr, value in attrs:
                if attr == 'alt':
                    alt = value
                elif attr == 'src':
                    src = value
            self.markdown.append(f'![{alt}]({src})')

        elif tag == 'br':
            self.markdown.append('  \n')

        elif tag == 'blockquote':
            self.markdown.append('\n> ')
            self.tag_stack.append(tag)

        elif tag in ('ul', 'ol'):
            if self.markdown and self.markdown[-1] != '\n':
                self.markdown.append('\n')
            self.tag_stack.append(tag)
            self.list_depth += 1

        elif tag == 'li':
            indent = '  ' * (self.list_depth - 1)
            parent_tag = self.tag_stack[-1] if self.tag_stack else 'ul'

            if parent_tag == 'ol':
                # For ordered lists, we'll use 1. for simplicity
                self.markdown.append(f'{indent}1. ')
            else:
                self.markdown.append(f'{indent}- ')

            self.tag_stack.append(tag)

        elif tag == 'hr':
            self.markdown.append('\n---\n')

        else:
            self.tag_stack.append(tag)

    def handle_endtag(self, tag: str):
        """Handle closing tags."""
        self._flush_text()

        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.markdown.append('\n')

        elif tag in ('strong', 'b'):
            self.current_text.append('**')

        elif tag in ('em', 'i'):
            self.current_text.append('*')

        elif tag == 'code':
            self.current_text.append('`')
            self.in_code = False

        elif tag == 'pre':
            self.markdown.append('\n```\n')

        elif tag == 'a':
            if self.tag_stack and isinstance(self.tag_stack[-1], tuple):
                _, url = self.tag_stack.pop()
                self.current_text.append(f']({url})')
            else:
                self.current_text.append(']()')

        elif tag == 'p':
            self.markdown.append('\n')

        elif tag == 'blockquote':
            self.markdown.append('\n')

        elif tag == 'li':
            self.markdown.append('\n')

        elif tag in ('ul', 'ol'):
            self.list_depth -= 1
            if self.list_depth == 0:
                self.markdown.append('\n')

        # Remove from stack
        if self.tag_stack and self.tag_stack[-1] == tag:
            self.tag_stack.pop()

    def handle_data(self, data: str):
        """Handle text data."""
        if data:
            # Clean up excessive whitespace
            if not self.in_code:
                data = ' '.join(data.split())

            if data:  # Only add if not empty after cleaning
                self.current_text.append(data)

    def _flush_text(self):
        """Flush accumulated text to markdown."""
        if self.current_text:
            text = ''.join(self.current_text)
            self.markdown.append(text)
            self.current_text = []

    def get_markdown(self) -> str:
        """Get the converted markdown."""
        self._flush_text()
        result = ''.join(self.markdown)

        # Clean up multiple consecutive newlines
        result = re.sub(r'\n{3,}', '\n\n', result)

        return result.strip() + '\n'


class HTMLConverter:
    """Convert HTML to Markdown."""

    @staticmethod
    def convert(html_content: str) -> str:
        """
        Convert HTML content to markdown.

        Args:
            html_content: Raw HTML string

        Returns:
            Markdown string
        """
        parser = HTMLToMarkdownParser()

        try:
            parser.feed(html_content)
        except Exception as e:
            print(f"Error parsing HTML: {e}")

        return parser.get_markdown()

    @staticmethod
    def convert_file(filepath: str) -> str:
        """Convert HTML file to markdown."""
        with open(filepath, 'r', encoding='utf-8') as f:
            html = f.read()

        return HTMLConverter.convert(html)


if __name__ == '__main__':
    test_html = """
    <h1>Title</h1>
    <p>This is a paragraph with <strong>bold</strong> and <em>italic</em> text.</p>
    <ul>
        <li>Item 1</li>
        <li>Item 2</li>
        <li>Item 3</li>
    </ul>
    <a href="https://example.com">Click here</a>
    <img src="image.png" alt="An image" />
    """

    converter = HTMLConverter()
    markdown = converter.convert(test_html)

    print("Converted markdown:")
    print(markdown)
