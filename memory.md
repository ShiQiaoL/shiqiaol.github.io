# 项目记忆

## 1. 项目目标

为 Xiaoqing Liu 搭建 GitHub Pages 个人学术主页。站点是纯静态 HTML + CSS，无构建步骤，默认部署到 `https://shiqiaol.github.io/`。

## 2. 当前阶段

- 当前进展：主页、研究页、论文页、SEO 文件与 Google Search Console 验证文件已在仓库中。
- 已完成内容：浅色简洁学术风格；主页包含头像、bio timeline、联系方式与研究主题；论文页包含 Google Scholar 自动生成区域；GitHub Actions 已改为定时抓取失败时保留现有论文页并跳过更新。
- 下一步任务：手动触发一次 workflow，确认手动模式下的实际抓取日志；如果长期需要完全可靠自动同步，应考虑改用稳定 API 数据源。

## 3. 项目目录与关键文件

- 项目根目录：`E:\OneDrive\person-web`
- 页面文件：`index.html`、`research.html`、`publications.html`
- 样式文件：`style.css`
- 资源目录：`assets/`
- 自动更新脚本：`scripts/update_scholar.py`
- GitHub Actions workflow：`.github/workflows/update_scholar.yml`
- SEO 文件：`robots.txt`、`sitemap.xml`、`googleac0b683c16979922.html`

## 4. 计算与软件环境

- 操作系统 / HPC：Windows 本地开发；GitHub Actions 使用 `ubuntu-latest`
- 调度系统：local / GitHub Actions
- Python 环境：本地未固定；Actions 使用 Python 3.11
- 主要软件：plain HTML/CSS、Python、`scholarly==1.7.11`
- 关键模型文件：不适用

## 5. 已确认的重要技术决定

- 站点不使用 JS 框架和构建工具，直接由 GitHub Pages 发布仓库根目录。
- `publications.html` 中 `<!-- AUTO-GENERATED:START -->` 到 `<!-- AUTO-GENERATED:END -->` 之间只允许脚本写入。
- Google Scholar ID 使用 GitHub Actions secret `SCHOLAR_ID` 注入，不写入源码。
- CV 文件当前不作为主导航或主要链接展示，因为用户说明 PDF 版本较旧。

## 6. 注意事项与坑

- `scholarly` 依赖抓取 Google Scholar，GitHub-hosted runner 上可能被 Google Scholar 限流或拦截。
- 定时 workflow 对 Scholar 抓取失败采用 fail-soft：不改 `publications.html`，不反复创建 issue；手动触发仍会失败以暴露配置问题。
- 不要手动编辑论文自动生成块，否则下次同步会覆盖。
- 工作区存在未跟踪的历史/本地文件，未明确要求时不要删除或提交。

## 7. 最近一次工作记录

- 日期：2026-05-31
- 用户需求：排查 GitHub Actions 自动更新论文失败原因。
- 已完成：创建项目记忆文件；通过 GitHub API 确认失败步骤是 `Update publications from Google Scholar`；本地同一 `SCHOLAR_ID` 可抓取 40 篇论文；workflow 和脚本已加固为定时失败不破坏页面、不重复开 issue。
- 未完成：本机没有 `gh` CLI，公开 API 无法下载完整 Actions 日志；未关闭历史自动创建的 issue。
- 下次继续时优先做：在 GitHub Actions 手动运行 `Update Academic Profile`，如失败则登录后查看完整 stderr；必要时改用非爬虫式数据源。
