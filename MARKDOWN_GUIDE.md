# Markdown Syntax Guide

A quick reference of the Markdown features used in this repository.

## Headings

```markdown
# Heading 1 (largest)
## Heading 2
### Heading 3
```

## Text formatting

**Bold text**, *Italic text*, ~~Strikethrough~~

```markdown
**Bold text**, *Italic text*, ~~Strikethrough~~
```

## Lists

Unordered list:

```markdown
- Item A
- Item B
  - Nested item B1 (indent with 2 spaces)
```

Ordered list:

```markdown
1. First step
2. Second step
```

## Code

Inline code: `print("Hello")`

Fenced code block (use a language name for syntax highlighting):

````markdown
```python
def greet(name):
    return f"Hello, {name}!"
```
````

## Links

```markdown
[GitHub](https://github.com)
```

## Tables

```markdown
| Column 1 | Column 2 | Column 3 |
|----------|:--------:|----------:|
| Left     | Centre   | Right     |
```

| Column 1 | Column 2 | Column 3 |
|----------|:--------:|----------:|
| Left     | Centre   | Right     |

## Blockquote

```markdown
> An important note or reference goes here.
```

> An important note or reference goes here.

## Horizontal divider

```markdown
---
```

---

## Images and badges

```markdown
![Alt text](https://example.com/image.png)
![Status](https://img.shields.io/badge/status-active-brightgreen)
```
