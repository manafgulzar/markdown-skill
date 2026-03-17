#!/usr/bin/env python3
"""
Markdown Validator - Validates markdown for syntax, structure, and best practices.
"""

import re
import json
from typing import List, Dict, Any, Tuple
from markdown_parser import MarkdownParser


class MarkdownValidator:
    """Validate markdown content for errors and best practices."""

    def __init__(self):
        self.errors: List[Dict[str, Any]] = []
        self.warnings: List[Dict[str, Any]] = []
        self.suggestions: List[Dict[str, Any]] = []
        self.content = ""
        self.lines: List[str] = []

    def validate(self, content: str) -> Dict[str, Any]:
        """
        Validate markdown content.

        Args:
            content: Raw markdown string

        Returns:
            Dictionary with validation results
        """
        self.content = content
        self.lines = content.split('\n')
        self.errors = []
        self.warnings = []
        self.suggestions = []

        # Run all validators
        self._validate_syntax()
        self._validate_structure()
        self._validate_best_practices()

        return self._format_report()

    def _validate_syntax(self) -> None:
        """Validate markdown syntax."""
        for i, line in enumerate(self.lines):
            # Check for unmatched brackets
            if self._has_unmatched_brackets(line):
                self.errors.append({
                    'type': 'syntax',
                    'severity': 'error',
                    'line': i + 1,
                    'message': 'Unmatched brackets detected',
                    'line_content': line
                })

            # Check for invalid link syntax
            invalid_links = self._find_invalid_links(line)
            for link in invalid_links:
                self.errors.append({
                    'type': 'syntax',
                    'severity': 'error',
                    'line': i + 1,
                    'message': f'Invalid link syntax: {link}',
                    'line_content': line
                })

            # Check for unmatched backticks
            if self._has_unmatched_backticks(line):
                self.warnings.append({
                    'type': 'syntax',
                    'severity': 'warning',
                    'line': i + 1,
                    'message': 'Unmatched backticks detected',
                    'line_content': line
                })

    def _validate_structure(self) -> None:
        """Validate markdown structure."""
        parser = MarkdownParser()
        ast = parser.parse(self.content)

        # Check heading hierarchy
        headings = [node for node in ast if node['type'] == 'heading']
        self._validate_heading_hierarchy(headings)

        # Check for orphaned code blocks
        self._check_orphaned_elements(ast)

        # Check empty sections
        self._check_empty_sections(ast)

        # Check YAML frontmatter
        self._validate_frontmatter()

    def _validate_best_practices(self) -> None:
        """Validate best practices."""
        for i, line in enumerate(self.lines):
            # Check for missing alt text in images
            images = re.findall(r'!\[([^\]]*)\]\([^)]+\)', line)
            for alt_text in images:
                if not alt_text.strip():
                    self.warnings.append({
                        'type': 'best_practice',
                        'severity': 'warning',
                        'line': i + 1,
                        'message': 'Missing alt text for image',
                        'line_content': line
                    })

            # Check for generic link text
            links = re.findall(r'\[([^\]]+)\]\([^)]+\)', line)
            for text in links:
                if text.lower() in ['click here', 'link', 'here', 'this']:
                    self.warnings.append({
                        'type': 'best_practice',
                        'severity': 'warning',
                        'line': i + 1,
                        'message': f'Generic link text: "{text}". Use descriptive text.',
                        'line_content': line
                    })

            # Check for code blocks without language identifier
            if line.strip() == '```':
                self.suggestions.append({
                    'type': 'best_practice',
                    'severity': 'suggestion',
                    'line': i + 1,
                    'message': 'Add language identifier to code block for syntax highlighting',
                    'line_content': line
                })

            # Check for line length
            if len(line) > 120:
                self.suggestions.append({
                    'type': 'line_length',
                    'severity': 'suggestion',
                    'line': i + 1,
                    'message': f'Line is {len(line)} characters (recommend < 120)',
                    'line_content': line[:50] + '...'
                })

            # Check for trailing whitespace
            if line != line.rstrip():
                self.warnings.append({
                    'type': 'formatting',
                    'severity': 'warning',
                    'line': i + 1,
                    'message': 'Trailing whitespace detected',
                    'line_content': repr(line)
                })

    def _has_unmatched_brackets(self, line: str) -> bool:
        """Check if line has unmatched brackets."""
        # Simple bracket matching
        bracket_pairs = {'[': ']', '{': '}', '(': ')'}
        stack = []

        for char in line:
            if char in bracket_pairs:
                stack.append(char)
            elif char in bracket_pairs.values():
                if not stack or bracket_pairs[stack[-1]] != char:
                    return True
                stack.pop()

        return len(stack) > 0

    def _find_invalid_links(self, line: str) -> List[str]:
        """Find invalid link syntax."""
        invalid = []

        # Check for incomplete links: missing closing paren
        incomplete = re.findall(r'\[([^\]]+)\]\([^)]*$', line)
        if incomplete:
            invalid.extend(incomplete)

        return invalid

    def _has_unmatched_backticks(self, line: str) -> bool:
        """Check if line has unmatched backticks."""
        # Count non-escaped backticks
        backtick_count = len(re.findall(r'(?<!\\)`', line))
        return backtick_count % 2 != 0

    def _validate_heading_hierarchy(self, headings: List[Dict[str, Any]]) -> None:
        """Validate heading hierarchy."""
        prev_level = 0

        for heading in headings:
            level = heading['level']

            # Check for skipped levels
            if level > prev_level + 1:
                self.warnings.append({
                    'type': 'structure',
                    'severity': 'warning',
                    'line': heading['line'] + 1,
                    'message': f'Heading level skipped: {prev_level} -> {level}',
                    'line_content': '#' * level + ' ' + heading['content']
                })

            prev_level = level

    def _check_orphaned_elements(self, ast: List[Dict[str, Any]]) -> None:
        """Check for orphaned block elements."""
        for i, node in enumerate(ast):
            if node['type'] == 'code_block' and i == 0:
                self.warnings.append({
                    'type': 'structure',
                    'severity': 'warning',
                    'line': node['line'] + 1,
                    'message': 'Code block at start of document without context'
                })

    def _check_empty_sections(self, ast: List[Dict[str, Any]]) -> None:
        """Check for empty sections (heading with no content)."""
        for i, node in enumerate(ast):
            if node['type'] == 'heading' and i + 1 < len(ast):
                next_node = ast[i + 1]
                if next_node['type'] == 'heading' and next_node.get('level', 0) <= node['level']:
                    self.suggestions.append({
                        'type': 'structure',
                        'severity': 'suggestion',
                        'line': node['line'] + 1,
                        'message': f'Heading "{node["content"]}" has no content',
                        'line_content': '#' * node['level'] + ' ' + node['content']
                    })

    def _validate_frontmatter(self) -> None:
        """Validate YAML frontmatter if present."""
        if not self.lines or not self.lines[0].strip().startswith('---'):
            return

        # Find closing ---
        end_idx = None
        for i in range(1, len(self.lines)):
            if self.lines[i].strip().startswith('---'):
                end_idx = i
                break

        if end_idx is None:
            self.errors.append({
                'type': 'frontmatter',
                'severity': 'error',
                'line': 1,
                'message': 'Unclosed YAML frontmatter (missing closing ---)'
            })
            return

        # Basic YAML validation
        frontmatter_lines = self.lines[1:end_idx]
        for i, line in enumerate(frontmatter_lines):
            # Simple check for basic YAML structure
            if line.strip() and ':' not in line:
                self.warnings.append({
                    'type': 'frontmatter',
                    'severity': 'warning',
                    'line': i + 2,
                    'message': 'Invalid YAML line in frontmatter',
                    'line_content': line
                })

    def _format_report(self) -> Dict[str, Any]:
        """Format validation results."""
        return {
            'valid': len(self.errors) == 0,
            'error_count': len(self.errors),
            'warning_count': len(self.warnings),
            'suggestion_count': len(self.suggestions),
            'errors': self.errors,
            'warnings': self.warnings,
            'suggestions': self.suggestions,
            'summary': self._create_summary()
        }

    def _create_summary(self) -> str:
        """Create a summary string."""
        parts = []

        if self.errors:
            parts.append(f"{len(self.errors)} error(s)")
        if self.warnings:
            parts.append(f"{len(self.warnings)} warning(s)")
        if self.suggestions:
            parts.append(f"{len(self.suggestions)} suggestion(s)")

        if not parts:
            return "No issues found!"

        return "Found: " + ", ".join(parts)

    def get_json_report(self) -> str:
        """Get validation report as JSON."""
        return json.dumps(self._format_report(), indent=2)

    def get_markdown_report(self) -> str:
        """Get validation report as markdown."""
        lines = ["# Markdown Validation Report\n"]

        lines.append(f"## Summary\n{self._create_summary()}\n")

        if self.errors:
            lines.append("## Errors\n")
            for err in self.errors:
                lines.append(f"- **Line {err['line']}**: {err['message']}")
                if 'line_content' in err:
                    lines.append(f"  `{err['line_content']}`")

        if self.warnings:
            lines.append("\n## Warnings\n")
            for warn in self.warnings:
                lines.append(f"- **Line {warn['line']}**: {warn['message']}")
                if 'line_content' in warn:
                    lines.append(f"  `{warn['line_content']}`")

        if self.suggestions:
            lines.append("\n## Suggestions\n")
            for sugg in self.suggestions:
                lines.append(f"- **Line {sugg['line']}**: {sugg['message']}")
                if 'line_content' in sugg:
                    lines.append(f"  `{sugg['line_content']}`")

        return "\n".join(lines)


if __name__ == '__main__':
    test_md = """# Test Document

This is a paragraph with **bold** [missing closing paren.

![](image.png)

## Another Section
"""

    validator = MarkdownValidator()
    report = validator.validate(test_md)

    print("JSON Report:")
    print(validator.get_json_report())
    print("\n\nMarkdown Report:")
    print(validator.get_markdown_report())
