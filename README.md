# shiqiaol.github.io

Xiaoqing Liu 的个人学术主页 — 纯静态 HTML + CSS，部署在 GitHub Pages。

## 本地预览

```sh
python -m http.server 8000
# 访问 http://localhost:8000
```

## 文件结构

| 路径 | 用途 |
|---|---|
| `index.html` | 首页（照片与姓名、第一人称简介、研究方向、代表论文） |
| `research.html` | 研究方向 |
| `publications.html` | 论文列表（自动同步 Google Scholar） |
| `style.css` | 唯一样式表（设计 token 在 `:root`）：白底、单栏窄版心 |
| `assets/` | 照片、社交分享卡、favicon、自托管字体（`assets/fonts/`） |
| `scripts/update_scholar.py` | 抓取并生成 publications 块 |
| `.github/workflows/update_scholar.yml` | 每周六自动同步 |
| `robots.txt`, `sitemap.xml` | SEO |

## 论文同步

```sh
pip install "scholarly==1.7.11"
SCHOLAR_ID=<id> python scripts/update_scholar.py
```

Windows PowerShell：`$env:SCHOLAR_ID = "<id>"` 然后运行。

CI 在 GitHub Actions 中每周六（UTC 0:00）自动跑，使用仓库 secret `SCHOLAR_ID`。定时任务遇到 Google Scholar 限流时会保留现有页面并跳过更新；手动触发仍会明确失败，方便排查配置问题。

## Google 搜索可发现性 — 部署后清单

代码层面已做：
- [x] JSON-LD `Person` schema（首页）
- [x] JSON-LD `ScholarlyArticle` schema（每条论文，下次 Scholar 同步生效）
- [x] `<link rel="canonical">`、Open Graph、Twitter Card
- [x] `robots.txt` + `sitemap.xml`

**需要手动做**：
1. 登录 [Google Search Console](https://search.google.com/search-console) → 添加 `https://shiqiaol.github.io/` → 提交 `sitemap.xml`
2. 在 ORCID profile 和 Google Scholar profile 中把 `https://shiqiaol.github.io/` 填为 personal homepage（建立反向链接）
3. 用 [Rich Results Test](https://search.google.com/test/rich-results) 输入站点 URL 验证 Person / ScholarlyArticle schema 被识别
4. 用 [PageSpeed Insights](https://pagespeed.web.dev/) 跑 Lighthouse，目标 SEO/Accessibility ≥95

## 设计

2026 年 12 月按顶尖学者个人主页的通行做法重做（参考了 Jon Barron、何恺明、Jun-Yan Zhu、Jiajun Wu、宋飏、Tian Xie、Chaitanya Joshi、付襄等人的主页）：白底、单栏窄版心、照片在姓名旁、第一人称简介、论文列表是主体。没有首屏大图、卡片、装饰插图和动画。以后要加图，只加照片或论文里的真实图。

## 照片与字体

- 照片用 `assets/portrait.jpg`（640×800，无 EXIF），4:5 显示在姓名左侧；原图是白底证件照，页面用浅灰底加 `mix-blend-mode: multiply` 让它有边界。`assets/xiaoqing-liu-portrait.jpg` 是原图。
- 字体自托管在 `assets/fonts/`：Inter（正文）、Source Serif 4（姓名、页面标题、首页论文标题），以及只含“刘晓庆”三个字的 Noto Serif SC 子集，均为 SIL Open Font License。
- 首页代表论文是手写的：标题、作者（本人加粗）、期刊卷期页码、Paper / arXiv 链接。以后想在标题左侧加论文配图，每篇给一张图即可。

## 项目约定

- `publications.html` 中 `<!-- AUTO-GENERATED:START -->` 和 `<!-- AUTO-GENERATED:END -->` 之间的内容只能由 `scripts/update_scholar.py` 写，不要手改
- CSS 设计 token 都定义在 `:root` 中，不要硬编码颜色；全站只有一种链接色
- 所有页面共用 header / footer / nav，保持一致
- 不使用构建工具，不引入 JavaScript 框架（全站只有 `publications.html` 末尾一段内联脚本：作者列表里本人姓名加粗、去掉年份标题下重复的年份、论文筛选框）
