# Agent Instructions — Xiaoqing Liu Academic Website

## Project Overview

Static academic personal website for Xiaoqing Liu (computational materials scientist). No build step, no bundler — plain HTML + CSS served directly.

## Structure

| Path | Purpose |
|---|---|
| `index.html` | Homepage (portrait and name, bio, research interests, selected publications) |
| `research.html` | Research directions, each with a short text and selected papers |
| `publications.html` | Publication list (partially auto-generated) |
| `style.css` | Single shared stylesheet (CSS custom properties in `:root`) |
| `assets/` | Portrait, social card, favicon, self-hosted fonts (`assets/fonts/`) |
| `scripts/update_scholar.py` | Python script that fetches publications from Google Scholar and rewrites a section of `publications.html` |
| `.github/workflows/update_scholar.yml` | GitHub Actions workflow — runs `update_scholar.py` weekly (Saturday) or on manual dispatch |

## Design

Rebuilt in December 2026 after the plain personal pages of leading researchers (Jon Barron, Kaiming He, Jun-Yan Zhu, Jiajun Wu, Yang Song, Tian Xie, Chaitanya Joshi, Xiang Fu): white page, one narrow column, portrait beside the name, first-person bio, publications as the main content. No hero picture, no cards, no decorative illustration, no animation. Pictures should be the portrait or real figures from the papers.

## Key Conventions

### HTML

- All pages share the same header/nav/footer markup. Keep it consistent across files. The homepage header has only the nav; the other pages also show the name on the left.
- Navigation uses `aria-current="page"` on the active link.
- A hand-written publication entry: title (`h3`), `.authors` with the owner in `<strong>`, `.venue` with the journal in `<em>` and the links in `.pub-links`.
- Fonts are self-hosted in `assets/fonts/`: **Inter** (text; italic for journal names), **Source Serif 4** (name, page titles, homepage paper titles) and a three-glyph subset of **Noto Serif SC** for 刘晓庆.
- The only script is the inline one at the end of `publications.html` (bold owner name, redundant year dropped, filter box).

### CSS

- Single file `style.css`, no preprocessor.
- Design tokens defined as CSS custom properties in `:root` — always use them: `--bg`, `--text`, `--muted`, `--line`, `--link`, `--link-hover`, `--portrait-bg`, `--max`, `--gutter`, `--sans`, `--serif`.
- One link colour, used only for links. No other accent colours, shadows or gradients.
- One media query rearranges the layout below 36rem.
- The class names inside the auto-generated publications block are styled in `style.css`; do not rename them in the script without updating the stylesheet.

### Auto-generated Publications

- In `publications.html`, the block between `<!-- AUTO-GENERATED:START -->` and `<!-- AUTO-GENERATED:END -->` is **machine-written**. Do not edit it by hand; changes will be overwritten by the next Scholar sync.
- The generation logic lives in `scripts/update_scholar.py` (uses `scholarly` library).
- The script requires the `SCHOLAR_ID` environment variable (stored as a GitHub secret).

### Images

- The portrait is `assets/portrait.jpg` (640×800); `assets/xiaoqing-liu-portrait.jpg` is the original. Its white background shows as a light grey tile through `mix-blend-mode: multiply`.
- `assets/og-card.jpg` is the social-preview card.

## Running Locally

Open any `.html` file directly in a browser, or use a simple local server:

```sh
python -m http.server 8000
```

## Running the Scholar Update Script

```sh
pip install scholarly
SCHOLAR_ID=<id> python scripts/update_scholar.py
```
