# Personal Website (Astro + Markdown)

## 视觉设计稿

在浏览器中打开 [Papergrid HTML 原型](docs/design/papergrid-prototype.html)，可预览首页、散文／摘录／游戏分类页以及两种正文排版。原型用于指导站点的视觉实现，正式站点由 Astro 构建。

## Run

```bash
npm install
npm run dev
```

## Build

```bash
npm run build
npm run preview
```

## Deploy to GitHub Pages

This repo includes workflow: `.github/workflows/deploy.yml`.

1. Push all source files to GitHub (do not upload `dist`).
2. In GitHub repo settings:
   - `Settings` -> `Pages`
   - `Source` = `GitHub Actions`
3. Push to `main` branch, workflow will deploy automatically.

## Add a post (no frontmatter)

1. Create one markdown file under `src/content/posts/`:

```text
src/content/posts/今天的随笔.md
```

2. Write content directly, no metadata block required.

3. If you need images, create a folder and reference with relative path:

```text
src/content/posts/今天的随笔/paper-note.svg
```

```md
![示例图](./今天的随笔/paper-note.svg)
```

## Optional post metadata

Posts use the filename as the title and the source file date by default. Add a Markdown frontmatter block only when a post needs a custom `title`, `date`, or `summary`. The optional `summary` is used as the subtitle.

## Markdown extensions vs Obsidian

This site uses custom remark plugins that differs from standard CommonMark:

| Feature | Syntax | Standard | This site |
|---|---|---|---|
| **Line breaks** | Single newline | Merged into space | `<br>` via `remark-breaks` |
| **Paragraph** | Blank line | `<p>` | `<p>` |

**Not supported** (Obsidian syntaxes that won't work here):

| Syntax | Example | What to use instead |
|---|---|---|
| Internal links | `[[文件名]]` | Standard markdown links |
| Callouts | `> [!note]` | Plain `>` blockquote |
| Comments | `%%注释%%` | Remove or keep as invisible text |
| Embedded images | `![[图.png]]` | `![](path)` |

## Footnotes in Markdown

Use standard GFM footnotes (already enabled):

```md
这是一个尾注示例[^1]。

[^1]: 这是尾注内容，可点击跳转与返回。
```

## Add a game

Create file `src/content/games/<slug>.md` with:

```yaml
title: "Game Name"
href: "https://example.com"
summary: "short description"
cover: "/images/games/cover.png"
date: 2026-03-16
```

## Custom remark plugins (from Obsidian)

以下语法移植自 Obsidian，写文章时可以直接使用：

- **单换行折行** — 直接换行即可，不需要行尾空格
