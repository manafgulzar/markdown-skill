#!/usr/bin/env python3
"""
Markdown Parser - Parses markdown and builds an AST.
Supports GitHub Flavored Markdown (GFM).
"""

import re
from typing import List, Dict, Any, Optional, Tuple


class MarkdownParser:
    """Parse markdown content and build an Abstract Syntax Tree."""

    def __init__(self):
        self.lines: List[str] = []
        self.pos = 0
        self.ast: List[Dict[str, Any]] = []

    def parse(self, content: str) -> List[Dict[str, Any]]:
        """
        Parse markdown content into an AST.

        Args:
            content: Raw markdown string

        Returns:
            List of AST nodes representing the markdown structure
        """
        self.lines = content.split('\n')
        self.pos = 0
        self.ast = []

        while self.pos < len(self.lines):
            self._parse_block()

        return self.ast

    def _parse_block(self) -> Optional[Dict[str, Any]]:
        """Parse a single block element."""
        if self.pos >= len(self.lines):
            return None

        line = self.lines[self.pos]

        # Skip empty lines
        if not line.strip():
            self.pos += 1
            return None

        # Headings
        heading = self._match_heading(line)
        if heading:
            self.ast.append(heading)
            self.pos += 1
            return heading

        # Code blocks
        if line.strip().startswith('```'):
            code_block = self._parse_code_block()
            if code_block:
                self.ast.append(code_block)
                return code_block

        # Blockquotes
        if line.strip().startswith('>'):
            blockquote = self._parse_blockquote()
            self.ast.append(blockquote)
            return blockquote

        # Lists
        if self._is_list_start(line):
            list_block = self._parse_list()
            self.ast.append(list_block)
            return list_block

        # Paragraph
        paragraph = self._parse_paragraph()
        if paragraph:
            self.ast.append(paragraph)
            return paragraph

        self.pos += 1
        return None

    def _match_heading(self, line: str) -> Optional[Dict[str, Any]]:
        """Match and parse heading."""
        match = re.match(r'^(#{1,6})\s+(.+)$', line)
        if match:
            level = len(match.group(1))
            content = match.group(2)
            return {
                'type': 'heading',
                'level': level,
                'content': content,
                'line': self.pos
            }
        return None

    def _parse_code_block(self) -> Optional[Dict[str, Any]]:
        """Parse a fenced code block."""
        if not self.lines[self.pos].strip().startswith('```'):
            return None

        start_line = self.pos
        fence_line = self.lines[self.pos]

        # Extract language identifier
        language = fence_line.strip()[3:].strip() or ''

        self.pos += 1
        code_lines = []

        while self.pos < len(self.lines):
            line = self.lines[self.pos]
            if line.strip().startswith('```'):
                self.pos += 1
                break
            code_lines.append(line)
            self.pos += 1

        return {
            'type': 'code_block',
            'language': language,
            'content': '\n'.join(code_lines),
            'line': start_line
        }

    def _parse_blockquote(self) -> Dict[str, Any]:
        """Parse a blockquote."""
        start_line = self.pos
        quote_lines = []

        while self.pos < len(self.lines):
            line = self.lines[self.pos]
            if not line.strip().startswith('>') and line.strip() != '':
                break

            # Remove the leading '>' and space
            if line.strip().startswith('>'):
                content = line.lstrip().lstrip('>').lstrip()
            else:
                content = line

            quote_lines.append(content)
            self.pos += 1

        return {
            'type': 'blockquote',
            'content': '\n'.join(quote_lines),
            'line': start_line
        }

    def _is_list_start(self, line: str) -> bool:
        """Check if line starts a list."""
        return bool(re.match(r'^[\s]*[-*+]\s+', line)) or \
               bool(re.match(r'^[\s]*\d+\.\s+', line))

    def _parse_list(self) -> Dict[str, Any]:
        """Parse a list (ordered or unordered)."""
        start_line = self.pos
        list_type = 'unordered'
        first_line = self.lines[self.pos]

        if re.match(r'^[\s]*\d+\.', first_line):
            list_type = 'ordered'

        items = []

        while self.pos < len(self.lines):
            line = self.lines[self.pos]

            if not line.strip():
                self.pos += 1
                continue

            if not self._is_list_start(line):
                break

            item = self._parse_list_item()
            items.append(item)

        return {
            'type': 'list',
            'list_type': list_type,
            'items': items,
            'line': start_line
        }

    def _parse_list_item(self) -> Dict[str, Any]:
        """Parse a single list item."""
        line = self.lines[self.pos]

        # Extract item content
        match = re.match(r'^[\s]*([-*+]|\d+\.)\s+(.+)$', line)
        if match:
            content = match.group(2)
        else:
            content = line.strip()

        self.pos += 1
        return {'content': content}

    def _parse_paragraph(self) -> Optional[Dict[str, Any]]:
        """Parse a paragraph."""
        start_line = self.pos
        para_lines = []

        while self.pos < len(self.lines):
            line = self.lines[self.pos]

            if not line.strip():
                break

            if self._is_block_start(line):
                break

            para_lines.append(line)
            self.pos += 1

        if para_lines:
            return {
                'type': 'paragraph',
                'content': '\n'.join(para_lines),
                'line': start_line
            }

        return None

    def _is_block_start(self, line: str) -> bool:
        """Check if line starts a new block element."""
        return bool(re.match(r'^#{1,6}\s+', line)) or \
               bool(line.strip().startswith('```')) or \
               bool(line.strip().startswith('>')) or \
               self._is_list_start(line)

    def get_ast(self) -> List[Dict[str, Any]]:
        """Get the current AST."""
        return self.ast

    def extract_text(self) -> str:
        """Extract all text content from the AST."""
        text_parts = []

        for node in self.ast:
            if node['type'] in ('heading', 'paragraph'):
                text_parts.append(node.get('content', ''))
            elif node['type'] == 'list':
                for item in node.get('items', []):
                    text_parts.append(item.get('content', ''))

        return '\n'.join(text_parts)

    def extract_headings(self) -> List[Dict[str, Any]]:
        """Extract all headings from the AST."""
        return [node for node in self.ast if node['type'] == 'heading']

    def extract_links(self) -> List[str]:
        """Extract all links from the markdown."""
        all_content = '\n'.join(self.lines)
        links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', all_content)
        return [url for _, url in links]


if __name__ == '__main__':
    # Test parser
    test_md = """# Heading 1

This is a paragraph with **bold** and *italic*.

- Item 1
- Item 2
  - Nested item

```python
def hello():
    print("Hello")
```

> This is a blockquote
"""

    parser = MarkdownParser()
    ast = parser.parse(test_md)

    import json
    print(json.dumps(ast, indent=2))
