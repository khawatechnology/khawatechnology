# khawa.tech

Static website of Khawa Technology, in French (`/`) and English (`/en/`).

- `content/`: the copy, one Markdown file per page and per language, and `llms.txt`
- `site/`: the generator (`build.py`, Python standard library only), the styles, the script and the redirects
- `images/`, `assets/icon/`: images and favicon

## Change a page

1. Edit the page in `content/fr/` and its counterpart in `content/en/`.
2. Preview: `python3 site/build.py --serve`, then http://127.0.0.1:4105/ and http://127.0.0.1:4105/relecture/ (all pages with their titles and descriptions). http://127.0.0.1:4105/composants/ shows every component with a sample from the real pages.
3. Commit and push. Netlify runs `python3 site/build.py --final` and publishes `public/`, which is not in the repository.

The build fails, and the site online does not change, when a text is missing from a page, a link or an image is broken, a figure has an unknown kind, a component is missing from the catalogue, a section used as a sample in the catalogue is renamed, or a `[à compléter : …]` placeholder remains.

A component named in a `> Composant :` line must be in `CATALOGUE`, in `site/build.py`. The samples are found by the title of their section: after renaming one in `content/fr/`, change it there too. Tests of the generator: `python3 -m unittest discover -s site`.

This repository is public: keep working notes out of `content/`.
