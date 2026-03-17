# Markdown Syntax Reference (GFM)

## Headings

```markdown
# H1 - Main heading
## H2 - Section heading
### H3 - Subsection
#### H4
##### H5
###### H6
```

## Text Emphasis

```markdown
*italic* or _italic_
**bold** or __bold__
***bold italic***
~~strikethrough~~
```

## Paragraphs & Line Breaks

```markdown
A paragraph is separated by blank lines.

This is a new paragraph.

For a line break within a paragraph,
end a line with two spaces or a backslash\
then start a new line.
```

## Lists

### Unordered Lists

```markdown
- Item 1
- Item 2
  - Nested item 2.1
  - Nested item 2.2
- Item 3
```

### Ordered Lists

```markdown
1. First item
2. Second item
   1. Nested item 2.1
   2. Nested item 2.2
3. Third item
```

### Task Lists (GFM)

```markdown
- [x] Completed task
- [ ] Incomplete task
- [ ] Another task
```

## Links

```markdown
[Link text](https://example.com)
[Link with title](https://example.com "Page Title")
<https://example.com>  # Autolink
[Reference link][ref]
[ref]: https://example.com
```

## Images

```markdown
![Alt text](./image.png)
![Alt text with title](./image.png "Image Title")
[Reference image][img]
[img]: ./image.png
```

## Code

### Inline Code

```markdown
Use `variable_name` in your text.
Escape backticks with `\`` if needed.
```

### Code Blocks

**Triple backticks with language:**

````markdown
```python
def hello():
    print("Hello, World!")
```

```javascript
function hello() {
  console.log("Hello, World!");
}
```

```html
<div>Hello, World!</div>
```
````

**Indented code (deprecated):**

```markdown
    def hello():
        print("Hello")
```

## Blockquotes

```markdown
> This is a blockquote.
> It continues on the next line.
>
> A new paragraph in the quote.

> Nested quote level 1
> > Nested quote level 2
```

## Horizontal Rule

```markdown
---
***
___
```

## Tables (GFM)

```markdown
| Header 1 | Header 2 | Header 3 |
|----------|----------|----------|
| Cell 1   | Cell 2   | Cell 3   |
| Cell 4   | Cell 5   | Cell 6   |

| Left | Center | Right |
|:-----|:--------:|-------:|
| A    |    B     |     C |
```

Alignment:
- `:---` = Left align
- `:---:` = Center align
- `---:` = Right align
- `---` = Default (left align)

## HTML

```markdown
<div>
  Raw HTML is supported.
</div>

<img src="image.png" alt="Alt text" />
```

## Escape Characters

```markdown
\*not italic\*
\[not a link\]
\# not a heading
\\ backslash
\` backtick
```

Special characters that need escaping:
```
\ ` * _ { } [ ] ( ) # + - . !
```

## Footnotes (Some Flavors)

```markdown
This is a note[^1].

[^1]: This is the footnote content.
```

## YAML Frontmatter

```markdown
---
title: Document Title
author: Author Name
date: 2024-01-01
tags: [markdown, documentation]
---

Document content starts here.
```

## Comments (HTML)

```markdown
<!-- This is a comment and won't be rendered -->
```

## Common Combinations

### Alert Block (GitHub)

```markdown
> [!NOTE]
> This is a note.

> [!IMPORTANT]
> This is important.

> [!WARNING]
> This is a warning.
```

### Definition List

```markdown
Term
:   Definition of the term.

Another term
:   Its definition.
```

### Mixed Content Example

```markdown
# My Document

Here's some introductory text with **bold** and *italic*.

## Section 1

This section contains:

- A list item
- Another list item
  - Nested item

```python
code example
```

> And a blockquote with [a link](https://example.com).

| Column 1 | Column 2 |
|----------|----------|
| Data     | More     |
```

## Whitespace Rules

- Blank lines separate blocks
- Indentation (2-4 spaces) creates nesting
- Trailing spaces have meaning (2+ spaces = line break)
- No tabs; use spaces only

## Quick Reference

| Element | Syntax |
|---------|--------|
| Heading | `# Text` |
| Bold | `**text**` |
| Italic | `*text*` |
| Strikethrough | `~~text~~` |
| Code | `` `code` `` |
| Link | `[text](url)` |
| Image | `![alt](url)` |
| List | `- item` or `1. item` |
| Blockquote | `> text` |
| Table | `\| col1 \| col2 \|` |
| Task | `- [ ] task` |
| Escape | `\` character |
