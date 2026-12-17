# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Static academic personal website for Xiaoqing Liu (computational materials scientist). No build step, no bundler — plain HTML + CSS served directly.

## Running Locally

```sh
python -m http.server 8000
```

## Updating Publications from Google Scholar

```sh
pip install scholarly
SCHOLAR_ID=<id> python scripts/update_scholar.py
```

On Windows PowerShell: `$env:SCHOLAR_ID = "<id>"` before running.

The script prints either "Updated publications.html with N publications." or "No publication changes detected." On CI, this runs weekly via `.github/workflows/update_scholar.yml` using `SCHOLAR_ID` from GitHub Secrets.

## Architecture

Three HTML pages (`index.html`, `research.html`, `publications.html`) share a single stylesheet (`style.css`) and the same header and footer. The design was rebuilt in December 2026 after the plain personal pages of leading researchers (Jon Barron, Kaiming He, Jun-Yan Zhu, Jiajun Wu, Yang Song, Tian Xie, Chaitanya Joshi, Xiang Fu): a white page, one narrow column, the portrait beside the name, a first-person bio, and publications as the main content. There is no hero picture, no cards, no decorative illustration and no animation. Keep it that way: pictures on the site should be the portrait or real figures from the papers.

**Auto-generated content**: In `publications.html`, the block between `<!-- AUTO-GENERATED:START -->` and `<!-- AUTO-GENERATED:END -->` is written exclusively by `scripts/update_scholar.py` (uses the `scholarly` library). Never hand-edit this block — it will be overwritten by the next Scholar sync.

**Profile photo**: `assets/portrait.jpg` (640×800, no EXIF), shown at 4:5 beside the name. It has a white studio background, so `.portrait` puts it on a light grey tile with `mix-blend-mode: multiply`. `assets/xiaoqing-liu-portrait.jpg` is the full-size original. `assets/og-card.jpg` is the 1200×630 social-preview card (portrait, name, one line, URL on white).

## Key Conventions

**HTML**: All pages share the same header/nav/footer markup — keep it consistent. The homepage header has only the nav; the other two pages also show the name on the left (`.site-name`). Use `aria-current="page"` on the active nav link. The homepage order is: portrait and name block (`.intro`), bio, Research, Selected publications. A hand-written publication entry is a title (`h3`), `.authors` with the owner in `<strong>`, and `.venue` with the journal in `<em>` followed by `.pub-links` (Paper / arXiv). Fonts are self-hosted in `assets/fonts/`: Inter (text, with an italic for journal names), Source Serif 4 (the name, page titles and paper titles on the homepage) and a three-glyph subset of Noto Serif SC for 刘晓庆. The only script on the site is the inline one at the end of `publications.html`: it sets the owner's name in bold in the generated author lists, drops the year from a line that sits under its year heading, and runs the filter box.

**CSS**: Single file `style.css`, no preprocessor. Design tokens are CSS custom properties in `:root` — always use them: `--bg`, `--text`, `--muted`, `--line`, `--link`, `--link-hover`, `--portrait-bg`, `--max` (column width), `--gutter`, `--sans`, `--serif`. One link colour, used only for links; no other accent colours, shadows or gradients. One media query rearranges the layout below 36rem. The class names inside the auto-generated publications block (`publication-year-group`, `publication-year`, `publication-list`, `publication-item`, `publication-title`, `publication-authors`, `publication-meta`) are styled here and must keep their names.
