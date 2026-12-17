# 项目记忆

## 1. 项目目标

为 Xiaoqing Liu 搭建 GitHub Pages 个人学术主页。站点是纯静态 HTML + CSS，无构建步骤，默认部署到 `https://shiqiaol.github.io/`。

## 2. 当前阶段

- 当前进展：主页、研究页、论文页、SEO 文件与 Google Search Console 验证文件已在仓库中。
- 已完成内容：2026-12-17 全站重做（见第 7 节）；主页包含照片与姓名、第一人称简介、研究方向、代表论文；论文页包含 Google Scholar 自动生成区域；GitHub Actions 已改为定时抓取失败时保留现有论文页并跳过更新。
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
- 字体自托管在 `assets/fonts/`，不引用外部字体服务。
- 版式照顶尖学者个人主页的通行做法：白底、单栏窄版心、照片在姓名旁、第一人称简介、论文是主体；不要首屏大图、卡片、装饰插图和动画。配图只用照片或论文里的真实图。
- `publications.html` 中 `<!-- AUTO-GENERATED:START -->` 到 `<!-- AUTO-GENERATED:END -->` 之间只允许脚本写入。
- Google Scholar ID 使用 GitHub Actions secret `SCHOLAR_ID` 注入，不写入源码。
- CV 文件当前不作为主导航或主要链接展示，因为用户说明 PDF 版本较旧。

## 6. 注意事项与坑

- `scholarly` 依赖抓取 Google Scholar，GitHub-hosted runner 上可能被 Google Scholar 限流或拦截。
- 定时 workflow 对 Scholar 抓取失败采用 fail-soft：不改 `publications.html`，不反复创建 issue；手动触发仍会失败以暴露配置问题。
- 不要手动编辑论文自动生成块，否则下次同步会覆盖。
- 工作区存在未跟踪的历史/本地文件，未明确要求时不要删除或提交。

## 7. 最近一次工作记录

- 日期：2026-12-17
- 用户需求：觉得个人主页不好看，要求重新设计。前两版（都没有进仓库）被否定：第一版是浅色极简排版加平面结构示意图，第二版是深色首屏加光线追踪渲染图和大图卡片。用户明确要求：先去看其他学者、尤其顶尖大佬的主页，跟着学。
- 第三版的做法：先用浏览器实地看了 17 个主页并截图（Jon Barron、何恺明、Andrej Karpathy、宋飏、Jun-Yan Zhu、Jiajun Wu、Tian Xie、Chaitanya Joshi、付襄、Yi-Lun Liao、Gabriele Corso、Simon Batzner、Tess Smidt、Aron Walsh 组、Hinton、Ceder 组、Astro Automata），量了字号、版心宽度、照片和论文条目的写法。共同点：白底、单栏窄版心（约 700 到 1000 px）、照片在姓名旁、第一人称简介、一种链接色、论文列表是主体（作者里本人加粗）、图片只有照片和论文里的真实图。深色大图首屏在这批主页里只有课题组宣传站（Astro Automata）在用。
- 已完成（第三版，全站重写，用户确认后经 PR 合并到 `master`）：
  - 首页：照片 + 姓名（含中文名）+ 职位单位 + 邮箱/Scholar/ORCID 一行链接；两段第一人称简介（原来的经历时间线并入第二段，并按惯例写上导师）；研究方向三条；代表论文四篇（纯文字：标题、作者、期刊、Paper / arXiv 链接）。
  - 研究页：三个方向，各一段文字 + 代表论文。论文页：筛选框、篇数统计；自动生成块逐字节未动，`update_scholar.py` 测试过仍能匹配和改写。
  - 字体换成 Inter + Source Serif 4（自托管）；新增 `assets/portrait.jpg`（页面用的照片）和社交分享卡 `assets/og-card.jpg`。
  - `README.md`、`CLAUDE.md`、`AGENTS.md` 已按新设计更新。
- 没做成的：想照 Jon Barron / Chaitanya Joshi 的做法给代表论文配上论文里的图，但 RSC、Wiley 的页面有人机验证拿不到图，所以先做成纯文字列表。每篇给一张图就能加上。
- 留意：arXiv:2601.17847 的 v2 标题已改为 “FIRE: Fine-Tuning and Stress-Testing Universal Interatomic Potentials for Solid–Solid Battery Interfaces”，页面上仍是原标题；首页给 JAP 教程那篇加了 arXiv:2506.21935 链接。
- 仓库里 `assets/research-mlip.svg`、`assets/research-catalysis.svg`、`assets/research-battery.svg` 是旧版页面用的示意图，新版不再引用，保留未删。
