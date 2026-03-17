# Contributing to Markdown Skill

First off, thanks for considering contributing to markdown-skill! It's people like you that make this skill such a great tool.

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the issue list as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

* **Use a clear and descriptive title**
* **Describe the exact steps which reproduce the problem**
* **Provide specific examples to demonstrate the steps**
* **Describe the behavior you observed after following the steps**
* **Explain which behavior you expected to see instead and why**
* **Include screenshots and animated GIFs if possible**
* **Include your Python version and OS**

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

* **Use a clear and descriptive title**
* **Provide a step-by-step description of the suggested enhancement**
* **Provide specific examples to demonstrate the steps**
* **Describe the current behavior and expected behavior**
* **Explain why this enhancement would be useful**

### Pull Requests

* Fill in the pull request template
* Follow the styleguide
* Include appropriate test cases if applicable
* Document new code with docstrings
* Add to CHANGELOG.md if the change is user-facing

## Styleguide

### Python Code

* Follow PEP 8 style guide
* Use descriptive variable and function names
* Add docstrings to all functions and classes
* Keep functions focused and small
* Use type hints where applicable

Example:

```python
def validate_syntax(content: str) -> bool:
    """
    Validate markdown syntax.

    Args:
        content: Raw markdown string

    Returns:
        True if syntax is valid, False otherwise
    """
    # Implementation
    pass
```

### Commit Messages

* Use the present tense ("Add feature" not "Added feature")
* Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
* Limit the first line to 72 characters or less
* Reference issues and pull requests liberally after the first line

Example:

```
Add validation for image alt text

- Check all images for descriptive alt text
- Add warning if alt text is missing
- Include in best practices validation

Fixes #123
```

### Documentation

* Use clear and concise language
* Include code examples where applicable
* Keep line length under 100 characters
* Update README.md if adding new features
* Update CHANGELOG.md with significant changes

## Development Setup

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/markdown-skill.git
   cd markdown-skill
   ```

3. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. Make your changes and test them

## Testing

While this skill doesn't have a formal test suite yet, please:

* Test your changes manually with various markdown files
* Test edge cases (empty files, special characters, etc.)
* Ensure existing functionality still works
* Document any test cases you used

Example test scenarios:

```python
# Test formatter with malformed input
formatter = MarkdownFormatter()
result = formatter.format("# Heading\n\n# Another")

# Test validator with intentional errors
validator = MarkdownValidator()
report = validator.validate("![](image.png)")  # Missing alt text
assert report['warning_count'] > 0
```

## Questions?

Feel free to open an issue with the label "question" or start a discussion in GitHub Discussions.

## Recognition

Contributors will be recognized in:
* CONTRIBUTORS.md (if added)
* Release notes for their contributions
* Commit history

Thank you for contributing! 🎉
