# Markdown Validation Rules

## Syntax Validation

### Links
- **Rule**: Links must have valid syntax `[text](url)` or `[text]`
- **Error**: Unmatched brackets or missing URL in link definition
- **Check**: Validate that all opening brackets are closed

### Code Blocks
- **Rule**: Inline code uses backticks, code blocks use triple backticks with optional language
- **Error**: Mismatched backticks, orphaned code blocks
- **Check**: Backtick count must be even

### Bold & Italic
- **Rule**: Must use `**text**` for bold or `*text*` for italic
- **Error**: Mismatched asterisks or underscores
- **Check**: Opening and closing markers must match

### Lists
- **Rule**: Use `-`, `*`, or `1.` consistently
- **Error**: Mixed list markers at same indent level
- **Check**: List items must have proper indentation

## Structural Validation

### Heading Hierarchy
- **Rule**: Headings should follow logical hierarchy (h1 -> h2 -> h3, not h1 -> h3)
- **Warning**: Skipped heading levels (h1 then h3)
- **Check**: Each heading level increase by maximum of 1

### Orphaned Elements
- **Rule**: Code blocks, blockquotes, and lists need proper context
- **Error**: Code block or blockquote not preceded by text or heading
- **Check**: Validate element context

### Empty Sections
- **Warning**: Heading with no content following it
- **Check**: Heading should be followed by content before next heading of same level

### Blank Lines
- **Rule**: Proper spacing between block elements
- **Warning**: Multiple consecutive blank lines
- **Check**: Use single blank lines between blocks

## Best Practices

### Images
- **Rule**: Images should have descriptive alt text
- **Error**: Missing alt text in image: `![](url)` should be `![description](url)`
- **Check**: All images must have non-empty alt text

### Links
- **Rule**: Links should have descriptive text
- **Warning**: Generic link text like "click here" or "link"
- **Check**: Avoid `[link](url)`, use descriptive text

### Link Validation
- **Rule**: Internal links should reference existing files/sections
- **Warning**: Links to non-existent files or sections (if checkable)
- **Check**: Verify relative link targets exist

### Frontmatter
- **Rule**: If present, YAML frontmatter should be valid
- **Error**: Malformed YAML in frontmatter
- **Check**: Valid YAML syntax between `---` markers

### Code Examples
- **Rule**: Code blocks should have language identifier for syntax highlighting
- **Warning**: Bare code blocks without language: ` ``` ` should be ` ```python `
- **Check**: Language identifiers for code blocks

### Line Length
- **Warning**: Very long lines (>120 characters)
- **Note**: Helpful for readability in editors

### Trailing Spaces
- **Rule**: No trailing whitespace at end of lines
- **Error**: Trailing spaces detected
- **Check**: Clean up line endings

## Error Categories

### Critical (Must Fix)
- Syntax errors that break markdown parsing
- Unmatched brackets
- Invalid YAML frontmatter
- Orphaned code blocks

### Warning (Should Fix)
- Missing alt text for images
- Heading hierarchy issues
- Skipped heading levels
- Generic link text

### Suggestion (Nice to Have)
- Line length suggestions
- Code block language recommendations
- Formatting consistency improvements
