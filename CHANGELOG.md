# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-03-17

### Added

- Initial release of markdown-skill
- **Markdown Parser**: Parse markdown and build Abstract Syntax Trees (AST)
  - Extract headings, links, and text content
  - Support for GitHub Flavored Markdown (GFM)
  - Full markdown element parsing

- **Markdown Validator**: Comprehensive validation with three severity levels
  - Syntax validation (brackets, links, code blocks, backticks)
  - Structural validation (heading hierarchy, orphaned elements, empty sections)
  - Best practices validation (missing alt text, generic links, line length, trailing spaces)
  - JSON and markdown report formats

- **Markdown Formatter**: Auto-format and prettify markdown
  - Normalize indentation and spacing
  - Format headings with proper spacing
  - Normalize list formatting
  - Clean up blockquotes and code blocks
  - Configurable line length and indent size

- **HTML to Markdown Converter**: Convert HTML documents to markdown
  - Support for common HTML tags (h1-h6, p, strong, em, a, img, ul, ol, li, etc.)
  - Preserve HTML structure in markdown format
  - Handle nested elements
  - Image alt text preservation

- **Plain Text to Markdown Converter**: Convert plain text to structured markdown
  - Auto-detect headings
  - Identify and format lists
  - Recognize code blocks
  - Format paragraphs and sections
  - Handle numbered and unordered lists

- **Documentation**:
  - Comprehensive validation rules reference
  - Formatting conventions guide
  - Complete GFM syntax reference
  - Usage examples and quick start guide

### Features

- ✅ GFM (GitHub Flavored Markdown) support
- ✅ No external dependencies (standard library only)
- ✅ Python 3.6+ compatible
- ✅ Multiple output formats (JSON, Markdown)
- ✅ Modular design for easy integration
- ✅ Configurable formatting options
- ✅ Comprehensive error reporting

### Documentation

- README with installation and quick start
- Inline code documentation and docstrings
- Reference files for validation rules, formatting rules, and markdown syntax
- Multiple usage examples

---

## Version History

### v1.0.0
Initial release with parser, validator, formatter, and two converters.

### Future Releases

Potential enhancements for future versions:
- Support for additional markdown flavors (CommonMark, Pandoc)
- Link validation (check if URLs are accessible)
- More converter options (Word documents, PDF)
- CLI tool wrapper
- Performance optimizations for large files
- Extended validation rules
- Custom validation rule support
- Markdown linting configuration file support (.markdownlint.json)
- Integration with other tools

---

For more information, see [README.md](README.md)
