---
name: markdown-skill
description: Comprehensive markdown formatting, validation, and conversion toolkit. Write beautiful, well-formatted markdown; validate syntax, structure, and best practices; convert HTML or plain text to markdown; and generate markdown from scratch. Use when working with markdown files, creating documentation, validating markdown quality, or converting content to markdown format.
---

# Markdown Skill

## Overview

This skill provides tools for markdown formatting, validation, and conversion. Use it to:

- **Format & prettify** markdown for consistency and readability
- **Validate** markdown for syntax errors, structural issues, and best practices
- **Convert** HTML or plain text to properly formatted markdown
- **Generate** markdown from scratch with proper structure

## Quick Start

### Format Markdown

To prettify and reformat existing markdown:

```python
from scripts.markdown_formatter import MarkdownFormatter

formatter = MarkdownFormatter()
formatted = formatter.format(markdown_content)
```

### Validate Markdown

To check for errors and best practices:

```python
from scripts.markdown_validator import MarkdownValidator

validator = MarkdownValidator()
report = validator.validate(markdown_content)
# Returns JSON with errors, warnings, and suggestions
```

### Convert to Markdown

**From HTML:**
```python
from scripts.html_to_markdown import HTMLConverter

converter = HTMLConverter()
markdown = converter.convert(html_content)
```

**From Plain Text:**
```python
from scripts.plaintext_to_markdown import PlaintextConverter

converter = PlaintextConverter()
markdown = converter.convert(text_content)
```

### Parse Markdown

To build an AST or analyze structure:

```python
from scripts.markdown_parser import MarkdownParser

parser = MarkdownParser()
ast = parser.parse(markdown_content)
```

## Validation Rules

See [references/validation_rules.md](references/validation_rules.md) for complete validation rules including:

- Syntax validation (brackets, links, code blocks)
- Structural validation (heading hierarchy, orphaned elements)
- Best practices (alt text, link validation, frontmatter)

## Formatting Conventions

See [references/formatting_rules.md](references/formatting_rules.md) for:

- Indentation and spacing standards
- Heading style conventions
- Code block formatting
- List formatting
- Link and image formatting

## Markdown Syntax Reference

See [references/markdown_syntax.md](references/markdown_syntax.md) for:

- Complete GFM syntax reference
- Extended markdown features
- Examples of each markdown element

## Output Formats

Validation output includes:
- **JSON format** for programmatic use
- **Markdown report** for human-readable results
- Error categorization (critical, warning, suggestion)

## Supported Features

- **Markdown dialect**: GitHub Flavored Markdown (GFM)
- **Conversion**: HTML, plain text -> markdown
- **Validation**: Syntax, structure, best practices, link checking
- **Formatting**: Auto-format, prettify, consistency enforcement
- **Parsing**: Full markdown AST generation
