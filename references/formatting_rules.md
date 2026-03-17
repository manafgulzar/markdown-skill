# Markdown Formatting Rules

## Indentation & Spacing

### Base Indentation
- Use 2 spaces for nested elements (lists, blockquotes)
- Never use tabs; use spaces consistently
- All code examples and indented blocks use 2-space indent

### Blank Lines
- One blank line between block elements (paragraphs, headings, lists)
- Two blank lines before top-level headings (except first)
- No blank lines within lists (between list items)
- One blank line between code block and surrounding text

### Line Length
- Target 80-100 characters for readability
- Hard limit 120 characters
- Break long lines naturally at sentence boundaries

## Heading Style

### Heading Levels
- Use `#` syntax only (not underline syntax)
- One space between `#` markers and text
- Headings should follow logical hierarchy
- Use Title Case for headings

### Examples
```
# H1 Heading
## H2 Heading
### H3 Heading
```

## Code Formatting

### Inline Code
- Use backticks for inline code: `variable_name`
- No spaces inside backticks
- For backticks in code, use triple backticks or escape

### Code Blocks
- Use triple backticks with language identifier
- Include language identifier for syntax highlighting
- One blank line before and after code block
- Indent code block content with 2 spaces

### Examples
```python
def hello_world():
    print("Hello, World!")
```

### Indented Code (Legacy)
- Not recommended; use triple backticks instead
- Only for very simple code snippets

## List Formatting

### Unordered Lists
- Use `-` for all unordered lists (not `*` or `+`)
- One space after `-`
- Nested items indented by 2 spaces
- One blank line between list and following content

### Ordered Lists
- Use `1.` for all ordered lists
- One space after period
- Nested items indented by 2 spaces
- Auto-renumbering not recommended; use explicit numbers

### Example
```
- Item 1
- Item 2
  - Nested item 2.1
  - Nested item 2.2
- Item 3
```

### Task Lists (GFM)
- Use `- [ ]` for unchecked and `- [x]` for checked
- Maintain consistent spacing

## Link & Image Formatting

### Links
- Use reference-style links for repeated URLs
- Inline format: `[text](url)`
- Reference format: `[text][ref]` with `[ref]: url` at bottom
- Prefer HTTPS URLs
- No whitespace inside brackets

### Images
- Always include descriptive alt text: `![alt text](url)`
- Keep alt text concise but descriptive
- No space between `!` and first bracket
- One blank line between images in sequence

### Examples
```
[Link text](https://example.com)

![Alt text describing image](./path/to/image.png)

[Reference link][ref]
[ref]: https://example.com
```

## Emphasis Formatting

### Bold
- Use `**text**` for bold (not `__text__`)
- No spaces inside asterisks

### Italic
- Use `*text*` for italic (not `_text_`)
- No spaces inside asterisks

### Bold + Italic
- Use `***text***` for both
- No spaces inside asterisks

## Blockquotes

- Use `>` for blockquotes
- One space after `>`
- Blank line before and after blockquote
- Multiple lines in blockquote: `>` on each line
- Nested blockquotes: `> >` for second level

### Example
```
> This is a blockquote.
> It can span multiple lines.
>
> > Nested blockquote
```

## Horizontal Rules

- Use `---` (three hyphens)
- Blank line before and after
- Not recommended except for major section breaks

## Special Characters

### Escaping
- Escape special characters with backslash: `\*`, `\#`, `\[`, `\]`
- Usually only needed when character would be interpreted as markdown

### Smart Quotes & Dashes
- Use straight quotes: `"` and `'` (not curly quotes)
- Use hyphens: `-` for ranges (not em-dashes)
- Use `--` for em-dash if needed

## Frontmatter

### YAML Frontmatter
```
---
title: Document Title
author: Author Name
date: 2024-01-01
---
```

- Valid YAML syntax required
- Proper quoting for special characters
- One blank line after closing `---`

## GFM Extensions

### Tables
- Use pipes and hyphens for table structure
- Alignment indicators: `:--` (left), `--:` (right), `:--:` (center)
- Blank line before and after table

### Strikethrough
- Use `~~text~~` for strikethrough
- No spaces inside tildes

### Autolinks
- Use `<url>` for automatic linking
- URLs are automatically recognized

## Summary of Conventions

| Element | Format | Notes |
|---------|--------|-------|
| Heading | `# Title` | One space after `#` |
| Bold | `**text**` | No internal spaces |
| Italic | `*text*` | No internal spaces |
| Code | `` `code` `` | Backticks, no spaces |
| List | `- item` | One space after `-` |
| Link | `[text](url)` | No internal spaces |
| Image | `![alt](url)` | No space after `!` |
| Quote | `> text` | One space after `>` |
