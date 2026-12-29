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


## Documentation quality checks

[Documentation checks](.github/workflows/quality.yml) runs on every push, on Sundays at 06:17 UTC and on demand. It runs independently of deployment so a remote outage cannot block publishing.

- **Internal links.** After a strict MkDocs build, [the link checker](scripts/check_links.py) resolves local destinations and HTML anchors, including links to images and downloadable files.
- **External links.** Lychee checks the deduplicated list of external links from the built pages. The Nextcloud project has a separate deployment on the same domain. The inventory in the job log maps each URL to its source pages.
- **English prose.** Vale checks Markdown in docs and this README against [portfolio rules](styles/Portfolio). Product naming errors fail the job. Repeated words and wordy phrases prompt review. Preserve intentional examples of original wording.

### Investigate a failure

Open [Documentation checks](https://github.com/gannazhyrnova/gannazhyrnova.github.io/actions/workflows/quality.yml) and select the failed run. Review the job log and Lychee summary. Check a reported URL in a signed-out browser before changing it. A blocked request or rate limit can prevent verification even when a link works. Re-run the job after a temporary outage. For email alerts, enable failed workflow notifications in your GitHub account settings.

After building locally, run these commands from the repository root with Python 3.13, Vale and Lychee installed.

```powershell
python scripts/check_links.py
lychee external-links.md
vale docs README.md
```

The generated external-links.md file is temporary. Delete it after checking.

LinkedIn sometimes returns HTTP 999 to automated clients. These URLs remain in the report for manual review. Only this response from www.linkedin.com is downgraded to a warning. A 404 or a timeout still fails the check.
