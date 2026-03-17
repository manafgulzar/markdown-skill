#!/usr/bin/env python3
"""
Plain Text to Markdown Converter - Converts plain text to markdown.
"""

import re
from typing import List


class PlaintextConverter:
    """Convert plain text to markdown."""

    @staticmethod
    def convert(text: str) -> str:
        """
        Convert plain text to markdown.

        Args:
            text: Plain text string

        Returns:
            Markdown string
        """
        converter = PlaintextToMarkdown()
        return converter.process(text)


class PlaintextToMarkdown:
    """Core converter for plain text to markdown."""

    def __init__(self):
        self.lines: List[str] = []
        self.result: List[str] = []

    def process(self, text: str) -> str:
        """Process plain text and convert to markdown."""
        self.lines = text.split('\n')
        self.result = []

        i = 0
        while i < len(self.lines):
            line = self.lines[i]

            # Detect headings (single-line, likely to be titles)
            if self._is_likely_heading(line, i):
                self.result.append(f'# {line.strip()}')
                self.result.append('')
                i += 1

            # Detect subheadings
            elif self._is_likely_subheading(line, i):
                self.result.append(f'## {line.strip()}')
                self.result.append('')
                i += 1

            # Detect lists (lines starting with * or -)
            elif self._is_list_start(line):
                i = self._process_list(i)

            # Detect numbered lists
            elif self._is_numbered_list_start(line):
                i = self._process_numbered_list(i)

            # Detect code blocks (multiple indented lines)
            elif self._is_code_block_start(line, i):
                i = self._process_code_block(i)

            # Detect paragraphs
            elif line.strip():
                i = self._process_paragraph(i)

            # Empty lines
            else:
                if self.result and self.result[-1] != '':
                    self.result.append('')
                i += 1

        # Clean up final result
        final = '\n'.join(self.result)

        # Remove excessive blank lines
        final = re.sub(r'\n{3,}', '\n\n', final)

        return final.strip() + '\n'

    def _is_likely_heading(self, line: str, index: int) -> bool:
        """Check if line is likely a heading."""
        if not line.strip():
            return False

        # Very first line that's not empty and relatively short
        if index == 0 and len(line.strip()) < 60:
            return True

        # Line followed by a line of equals or dashes
        if index + 1 < len(self.lines):
            next_line = self.lines[index + 1]
            if re.match(r'^[=\-]{3,}$', next_line.strip()):
                return True

        return False

    def _is_likely_subheading(self, line: str, index: int) -> bool:
        """Check if line is likely a subheading."""
        if not line.strip() or index == 0:
            return False

        # Relatively short line that stands alone
        if len(line.strip()) < 50 and not line.startswith('  '):
            # Check if it's followed by content
            if index + 1 < len(self.lines):
                next_line = self.lines[index + 1]
                if next_line.strip() and not self._is_list_start(next_line):
                    # Check if previous line was empty (paragraph break)
                    if index > 0 and not self.lines[index - 1].strip():
                        return True

        return False

    def _is_list_start(self, line: str) -> bool:
        """Check if line starts a list."""
        return bool(re.match(r'^[\s]*[-*+]\s+', line))

    def _is_numbered_list_start(self, line: str) -> bool:
        """Check if line starts a numbered list."""
        return bool(re.match(r'^[\s]*\d+[\.)]\s+', line))

    def _process_list(self, start_index: int) -> int:
        """Process an unordered list."""
        i = start_index

        while i < len(self.lines):
            line = self.lines[i]

            if not self._is_list_start(line):
                break

            # Normalize list marker to -
            match = re.match(r'^(\s*)([-*+])\s+(.*)', line)
            if match:
                indent = match.group(1)
                content = match.group(3)
                self.result.append(f'{indent}- {content}')
            else:
                self.result.append(line)

            i += 1

        self.result.append('')
        return i

    def _process_numbered_list(self, start_index: int) -> int:
        """Process a numbered list."""
        i = start_index
        item_num = 1

        while i < len(self.lines):
            line = self.lines[i]

            if not self._is_numbered_list_start(line):
                break

            # Extract indent and content
            match = re.match(r'^(\s*)\d+[\.)]\s+(.*)', line)
            if match:
                indent = match.group(1)
                content = match.group(2)
                self.result.append(f'{indent}{item_num}. {content}')
                item_num += 1
            else:
                self.result.append(line)

            i += 1

        self.result.append('')
        return i

    def _is_code_block_start(self, line: str, index: int) -> bool:
        """Check if line starts a code block (multiple indented lines)."""
        if not line.startswith('    '):  # 4 spaces
            return False

        # Check if next line is also indented
        if index + 1 < len(self.lines):
            next_line = self.lines[index + 1]
            if next_line.startswith('    ') or not next_line.strip():
                return True

        return False

    def _process_code_block(self, start_index: int) -> int:
        """Process a code block."""
        i = start_index
        code_lines = []

        while i < len(self.lines):
            line = self.lines[i]

            if line.strip() and not line.startswith('    '):
                break

            if line.startswith('    '):
                code_lines.append(line[4:])  # Remove 4-space indent
            elif not line.strip():
                code_lines.append('')

            i += 1

        # Add code block with markdown syntax
        if code_lines:
            self.result.append('```')
            self.result.extend(code_lines)
            self.result.append('```')
            self.result.append('')

        return i

    def _process_paragraph(self, start_index: int) -> int:
        """Process a paragraph."""
        i = start_index
        para_lines = []

        while i < len(self.lines):
            line = self.lines[i]

            if not line.strip():
                break

            if (self._is_list_start(line) or
                self._is_numbered_list_start(line) or
                self._is_code_block_start(line, i) or
                self._is_likely_heading(line, i) or
                self._is_likely_subheading(line, i)):
                break

            para_lines.append(line.strip())
            i += 1

        if para_lines:
            # Join lines to form paragraph
            paragraph = ' '.join(para_lines)

            # Clean up excessive whitespace
            paragraph = re.sub(r'\s+', ' ', paragraph).strip()

            self.result.append(paragraph)
            self.result.append('')

        return i


if __name__ == '__main__':
    test_text = """
My Document

This is a section heading
===========================

This is a paragraph. It contains some text that spans
multiple lines in the plain text format. We need to
join them together properly.

- Item 1
- Item 2
- Item 3

Another paragraph with more content.

    code block example
    line 2 of code
    line 3 of code

End of document.
"""

    converter = PlaintextConverter()
    markdown = converter.convert(test_text)

    print("Converted markdown:")
    print(markdown)
