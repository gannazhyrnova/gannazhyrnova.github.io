# Anna Zhyrnova · Technical writing portfolio

[Visit the portfolio](https://gannazhyrnova.github.io/) · [Download my résumé](https://gannazhyrnova.github.io/files/Anna-Zhyrnova-CV.pdf) · [Contact me](https://gannazhyrnova.github.io/contact/)

I write software documentation in English and Ukrainian. I also edit Rocky Linux documentation and research how AI changes technical writing workflows.

## Selected work

| Project | What to look for |
| --- | --- |
| [Dental Space One](https://gannazhyrnova.github.io/portfolio/technical-writing/#dental-space-one) | Compare the same order-entry procedure in English and Ukrainian. |
| [Rocky Linux](https://gannazhyrnova.github.io/open-source/) | Review before-and-after examples alongside the merged pull requests. |
| [Nextcloud Files](https://gannazhyrnova.github.io/portfolio/api-documentation/) | Follow a share ID from creation to removal in an OpenAPI example. |
| [AI and technical writing](https://gannazhyrnova.github.io/articles/) | Explore eight articles based on a survey of 48 participants in 19 countries. |

## Preview locally

Run these commands in PowerShell from the repository root with Python 3.13 installed.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m mkdocs serve
```

Open [the local preview](http://127.0.0.1:8000/). Edit Markdown in `docs/`, navigation in `mkdocs.yml` and styling in `docs/stylesheets/`.

## Build and publish

Run `.\.venv\Scripts\python.exe -m mkdocs build --strict` before pushing. The [GitHub Actions workflow](.github/workflows/pages.yml) builds and deploys the site to GitHub Pages on pushes to `main`.
