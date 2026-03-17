#!/usr/bin/env python3
"""
Markdown Formatter - Formats and prettifies markdown.
"""

import re
from typing import List


class MarkdownFormatter:
    """Format and prettify markdown content."""

    def __init__(self, indent=2, max_line_length=100):
        self.indent = indent
        self.max_line_length = max_line_length

    def format(self, content: str) -> str:
        """
        Format markdown content.

        Args:
            content: Raw markdown string

        Returns:
            Formatted markdown string
        """
        lines = content.split('\n')
        formatted_lines = []

        for i, line in enumerate(lines):
            # Format the line
            formatted = self._format_line(line, i, lines)
            formatted_lines.append(formatted)

        # Process the entire content
        result = '\n'.join(formatted_lines)

        # Clean up spacing
        result = self._normalize_spacing(result)

        return result.strip() + '\n'

    def _format_line(self, line: str, index: int, all_lines: List[str]) -> str:
        """Format a single line."""
        # Preserve empty lines
        if not line.strip():
            return ''

        # Format headings
        if line.strip().startswith('#'):
            return self._format_heading(line)

        # Format lists
        if re.match(r'^[\s]*[-*+]\s+', line) or re.match(r'^[\s]*\d+\.\s+', line):
            return self._format_list_item(line)

        # Format blockquotes
        if line.strip().startswith('>'):
            return self._format_blockquote(line)

        # Regular line
        return self._format_paragraph_line(line)

    def _format_heading(self, line: str) -> str:
        """Format heading: # Title (with one space after #)."""
        match = re.match(r'^(#{1,6})\s*(.*?)$', line)
        if match:
            hashes = match.group(1)
            content = match.group(2).strip()
            return f'{hashes} {content}'
        return line

    def _format_list_item(self, line: str) -> str:
        """Format list item."""
        # Get indentation
        indent_match = re.match(r'^(\s*)', line)
        indent = indent_match.group(1) if indent_match else ''

        # Match list marker and content
        list_match = re.match(r'^(\s*)([-*+]|\d+\.)\s*(.*?)$', line)
        if list_match:
            indentation = list_match.group(1)
            marker = list_match.group(2)
            content = list_match.group(3)

            # Normalize indentation to spaces
            normalized_indent = self._normalize_indent(indentation)

            return f'{normalized_indent}{marker} {content}'

        return line

    def _format_blockquote(self, line: str) -> str:
        """Format blockquote."""
        # Remove leading spaces and extract content
        stripped = line.lstrip()

        if stripped.startswith('>'):
            # Get any leading spaces before the >
            leading_spaces = len(line) - len(stripped)

            # Extract content after >
            content = stripped[1:].lstrip()

            return f'> {content}'

        return line

    def _format_paragraph_line(self, line: str) -> str:
        """Format paragraph line."""
        # Remove trailing whitespace
        line = line.rstrip()

        # Don't break code blocks
        if line.strip().startswith('```'):
            return line

        return line

    def _normalize_indent(self, indent: str) -> str:
        """Normalize indentation to spaces."""
        # Convert tabs to spaces
        normalized = indent.expandtabs(self.indent)

        # Round to nearest indent level
        indent_level = len(normalized) // self.indent
        return ' ' * (indent_level * self.indent)

    def _normalize_spacing(self, content: str) -> str:
        """Normalize spacing in markdown."""
        lines = content.split('\n')
        result = []

        prev_empty = False

        for line in lines:
            is_empty = not line.strip()

            # Skip multiple consecutive empty lines
            if is_empty and prev_empty:
                continue

            result.append(line)
            prev_empty = is_empty

        return '\n'.join(result)

    def prettify_links(self, content: str) -> str:
        """Prettify link formatting."""
        # Convert reference-style links for repeated URLs
        # This is a simple version; a full implementation would be more complex

        # Ensure proper spacing around links
        content = re.sub(r'\]\s*\(', '](', content)

        return content

    def ensure_blank_lines_between_blocks(self, content: str) -> str:
        """Ensure blank lines between block elements."""
        lines = content.split('\n')
        result = []

        for i, line in enumerate(lines):
            result.append(line)

            # Check if we should add a blank line
            if i < len(lines) - 1:
                next_line = lines[i + 1]

                # Add blank line between different block types
                if self._is_block_boundary(line, next_line):
                    if next_line.strip() and line.strip():
                        result.append('')

        return '\n'.join(result)

    def _is_block_boundary(self, line: str, next_line: str) -> bool:
        """Check if there's a block boundary between lines."""
        line_type = self._get_line_type(line)
        next_type = self._get_line_type(next_line)

        # Add blank line between different block types
        return line_type != next_type and line_type != 'text' and next_type != 'text'

    def _get_line_type(self, line: str) -> str:
        """Determine the type of line."""
        if not line.strip():
            return 'empty'

        if line.strip().startswith('#'):
            return 'heading'

        if line.strip().startswith('```'):
            return 'code'

        if line.strip().startswith('>'):
            return 'blockquote'

        if re.match(r'^[\s]*[-*+]\s+', line):
            return 'list'

        if re.match(r'^[\s]*\d+\.\s+', line):
            return 'list'

        return 'text'


if __name__ == '__main__':
    test_md = """#Heading Without Space
-Item without space
>Blockquote without space

Paragraph with   extra    spaces.

  Indented with tabs and spaces

[Link](  https://example.com  )

This is another paragraph.
"""

    formatter = MarkdownFormatter()
    formatted = formatter.format(test_md)

    print("Formatted markdown:")
    print(formatted)
