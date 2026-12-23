# khawa.tech

Static website of Khawa Technology, in French (`/`) and English (`/en/`).

- `content/`: the copy, one Markdown file per page and per language, and `llms.txt`
- `site/`: the generator (`build.py`, Python standard library only), the styles, the script and the redirects
- `images/`, `assets/icon/`: images and favicon

## Change a page

1. Edit the page in `content/fr/` and its counterpart in `content/en/`.
2. Preview: `python3 site/build.py --serve`, then http://127.0.0.1:4105/ and http://127.0.0.1:4105/relecture/ (all pages with their titles and descriptions).
3. Commit and push. Netlify runs `python3 site/build.py --final` and publishes `public/`, which is not in the repository.

The build fails, and the site online does not change, when a text is missing from a page, a link or an image is broken, or a `[à compléter : …]` placeholder remains.

This repository is public: keep working notes out of `content/`.
