# Markdown Skill

A comprehensive markdown formatting, validation, and conversion toolkit for Claude Code.

## Features

✨ **Format & Beautify** - Auto-format markdown with consistent spacing, indentation, and conventions
🔍 **Validate** - Check for syntax errors, structural issues, and best practices
🔄 **Convert** - Transform HTML or plain text into clean markdown
📊 **Parse** - Build Abstract Syntax Trees and extract markdown structure
📝 **Multiple Output Formats** - JSON reports for automation, markdown reports for humans

## Installation

### Option 1: Direct File (Recommended)

1. Download the latest `markdown-skill.skill` from [Releases](https://github.com/YOUR_USERNAME/markdown-skill/releases)
2. In Claude Code, run:
   ```bash
   /skill-install /path/to/markdown-skill.skill
   ```

### Option 2: From Repository

```bash
git clone https://github.com/YOUR_USERNAME/markdown-skill.git
cd markdown-skill
# Build/package the skill if needed
```

## Quick Start

### Format Markdown

```python
from scripts.markdown_formatter import MarkdownFormatter

formatter = MarkdownFormatter()
formatted = formatter.format(markdown_content)
print(formatted)
```

### Validate Markdown

```python
from scripts.markdown_validator import MarkdownValidator

validator = MarkdownValidator()
report = validator.validate(markdown_content)

# Get JSON report
print(validator.get_json_report())

# Get markdown report
print(validator.get_markdown_report())
```

### Convert HTML to Markdown

```python
from scripts.html_to_markdown import HTMLConverter

converter = HTMLConverter()
markdown = converter.convert(html_content)
print(markdown)
```

### Convert Plain Text to Markdown

```python
from scripts.plaintext_to_markdown import PlaintextConverter

converter = PlaintextConverter()
markdown = converter.convert(text_content)
print(markdown)
```

### Parse Markdown

```python
from scripts.markdown_parser import MarkdownParser

parser = MarkdownParser()
ast = parser.parse(markdown_content)

# Extract information
headings = parser.extract_headings()
links = parser.extract_links()
text = parser.extract_text()
```

## Documentation

- **[Validation Rules](./references/validation_rules.md)** - Complete list of validation checks
- **[Formatting Rules](./references/formatting_rules.md)** - Formatting conventions and standards
- **[Markdown Syntax Reference](./references/markdown_syntax.md)** - GFM syntax guide with examples

## Components

### Scripts

- **`markdown_parser.py`** - Parse markdown and build AST
- **`markdown_validator.py`** - Validate markdown for errors and best practices
- **`markdown_formatter.py`** - Format and prettify markdown
- **`html_to_markdown.py`** - Convert HTML to markdown
- **`plaintext_to_markdown.py`** - Convert plain text to markdown

### Supported Markdown Dialect

GitHub Flavored Markdown (GFM) with support for:
- Standard markdown syntax
- Tables
- Strikethrough
- Task lists
- Code blocks with language identifiers
- YAML frontmatter

## Usage Examples

### Format an Entire Document

```python
from scripts.markdown_formatter import MarkdownFormatter

# Read markdown file
with open('document.md', 'r') as f:
    content = f.read()

# Format
formatter = MarkdownFormatter(indent=2, max_line_length=100)
formatted = formatter.format(content)

# Write back
with open('document.md', 'w') as f:
    f.write(formatted)
```

### Validate and Report

```python
from scripts.markdown_validator import MarkdownValidator

validator = MarkdownValidator()
report = validator.validate(markdown_content)

if not report['valid']:
    print(f"Found {report['error_count']} error(s)")
    for error in report['errors']:
        print(f"Line {error['line']}: {error['message']}")
```

### Batch Convert HTML Files

```python
from scripts.html_to_markdown import HTMLConverter
import os

converter = HTMLConverter()

for html_file in os.listdir('html_files'):
    if html_file.endswith('.html'):
        with open(f'html_files/{html_file}', 'r') as f:
            html = f.read()

        markdown = converter.convert(html)

        md_file = html_file.replace('.html', '.md')
        with open(f'markdown_files/{md_file}', 'w') as f:
            f.write(markdown)
```

## Validation Levels

### 🔴 Errors (Critical)
Must be fixed - markdown won't parse correctly:
- Unmatched brackets
- Invalid link syntax
- Malformed frontmatter

### 🟡 Warnings (Important)
Should be fixed - may affect readability or compatibility:
- Missing image alt text
- Generic link text ("click here")
- Heading hierarchy issues
- Trailing whitespace

### 🟢 Suggestions (Nice to Have)
Optional improvements:
- Long lines (>120 characters)
- Missing code block language identifiers
- Empty sections

## Requirements

- Python 3.6+
- No external dependencies (uses standard library only)

## Configuration

### Formatter Options

```python
formatter = MarkdownFormatter(
    indent=2,              # Spaces for indentation (default: 2)
    max_line_length=100    # Target line length (default: 100)
)
```

## Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## License

MIT License - see [LICENSE](LICENSE) file for details

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history and updates.

## Support

- 📖 Read the [documentation](./references/)
- 🐛 Report bugs via [GitHub Issues](https://github.com/YOUR_USERNAME/markdown-skill/issues)
- 💬 Discuss features in [GitHub Discussions](https://github.com/YOUR_USERNAME/markdown-skill/discussions)

## Author

Created for Claude Code skills ecosystem

---

**Made with ❤️ for better markdown**
