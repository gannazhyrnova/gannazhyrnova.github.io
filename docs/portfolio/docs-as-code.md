---
description: "Explore the Docker Wiki review process and the publishing workflow behind this site."
---

# Docs as Code

**University project · TCLoc · Team documentation**

## Docker documentation · Review a task as a new user

Our TCLoc team created a GitHub Wiki for new Docker users. I opened [16 peer review issues](https://github.com/gannazhyrnova/uni_APIcouse/issues?q=is%3Aissue+author%3Agannazhyrnova) to organize the review. Each issue linked to the draft and provided space to track the author, reviewer and status.

The checklist below illustrates how I would review a tutorial. The linked issues show the team’s process.

[Project wiki](https://github.com/gannazhyrnova/uni_APIcouse/wiki) · [Troubleshooting review](https://github.com/gannazhyrnova/uni_APIcouse/issues/13) · [API specification review](https://github.com/gannazhyrnova/uni_APIcouse/issues/16)

### Review checklist for a container tutorial

1. Start from the prerequisites. Can a reader tell whether the instructions assume Docker Desktop or an available Docker Engine?
2. Run the steps in order. Record the container name and host port exactly as the tutorial introduces them.
3. Compare the result with the promised outcome. A container can be running while the reader still cannot reach the application.
4. Follow the troubleshooting link. Check whether it distinguishes a stopped container from an incorrect host port.
5. Repeat the cleanup steps using the same container name. Flag any instruction that might affect unrelated containers.

## Building this portfolio

**Personal project · Markdown, MkDocs Material and GitHub Actions**

A change to the English version of a bilingual guide can affect two pages here. Keeping the source in Git lets me find both references, review them together and publish the update in one commit.

| File | Purpose |
| --- | --- |
| [docs/](https://github.com/gannazhyrnova/gannazhyrnova.github.io/tree/main/docs) | Markdown topics, the portrait and the downloadable résumé |
| [mkdocs.yml](https://github.com/gannazhyrnova/gannazhyrnova.github.io/blob/main/mkdocs.yml) | Navigation, theme and Markdown extensions |
| [overrides/](https://github.com/gannazhyrnova/gannazhyrnova.github.io/tree/main/overrides) | Page metadata, social previews and the custom 404 page |
| [pages.yml](https://github.com/gannazhyrnova/gannazhyrnova.github.io/blob/main/.github/workflows/pages.yml) | Build and deployment on pushes to main |

### From draft to publication

1. Edit the Markdown and preview the site locally with `python -m mkdocs serve`.
2. Check links, layout and wording. Run a strict build to catch configuration errors.
3. Push the reviewed changes to `main`. GitHub Actions installs the dependencies, builds the site and deploys it to GitHub Pages.
4. Open the [workflow history](https://github.com/gannazhyrnova/gannazhyrnova.github.io/actions) and verify the published page.

### Local checks

From the project root, with the Python environment active, I use these checks before a commit.

```powershell
git status --short
python -m mkdocs build --strict
git diff --check
```

I review new files separately because an ordinary Git diff omits untracked files. Then I preview the affected page in both themes and follow its links. A successful build alone cannot confirm that a reader can finish the task.

---

[All work samples](../portfolio.md)
