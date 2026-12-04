# Papergrid

用 Astro 和 Markdown 搭建的个人网站，收录散文、摘录和独立游戏作品。

[正式网站](https://guopanqi.github.io/personal-website/) · [视觉设计稿](docs/design/papergrid-prototype.html)

## 设计与排版

- **页面布局**沿用视觉稿的纸张底色、居中窄栏和小栏目标题。文章整行可点击，日期靠右，游戏用紧凑的缩略图卡片。
- **中文正文**用 Heti 排版，保留网站自己的阅读宽度、行高和单条常驻链接下划线。 [Heti](https://github.com/sivan/heti)
- **换行**沿用在 Obsidian 里的写法。Markdown 中按一次回车，网页上也会换行，空行仍然分段。 [remark-breaks](https://github.com/remarkjs/remark-breaks)
- **表格和脚注**使用 Astro 内置的 GitHub 风格 Markdown 支持。 [Astro Markdown 文档](https://docs.astro.build/en/guides/markdown-content/)

## 本地预览

```bash
npm ci
npm run dev
```

## 更新内容

- **散文和摘录**放进 `src/content/posts/散文/` 或 `src/content/posts/摘录/`。默认用文件名作标题，需要副标题时在 Markdown 开头加 `summary`。配图用相对路径。
- **游戏**放进 `src/content/games/`，可参考[《逃往南方》](src/content/games/逃往南方.md)的写法。

推送到 `main` 后，GitHub Actions 会自动构建并发布到 GitHub Pages。本地运行 `npm run build` 可以检查构建。

## 第三方许可证

Astro、Heti、remark-breaks 和 Astro 内置的 remark-gfm 均采用 MIT 许可证。随网站发布的 Heti 样式附有[原版权与许可证声明](public/third-party-notices.txt)。
