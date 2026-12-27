# Docs as Code

**TCLoc · Team project and individual workflow**

## Docker documentation · Review a task as a new user

Our TCLoc team developed a GitHub Wiki for Docker users. The examples below show the team’s review process. The checklist is my portfolio walkthrough of how I would review a task.

[Project wiki](https://github.com/gannazhyrnova/uni_APIcouse/wiki) · [Troubleshooting review](https://github.com/gannazhyrnova/uni_APIcouse/issues/13) · [API specification review](https://github.com/gannazhyrnova/uni_APIcouse/issues/16)

### Review checklist for a container tutorial

1. Start from the prerequisites. Can a reader tell whether the instructions assume Docker Desktop or an available Docker Engine?
2. Run the steps in order. Record the container name and host port exactly as the tutorial introduces them.
3. Compare the result with the promised outcome. A container can be running while the reader still cannot reach the application.
4. Follow the troubleshooting link. Check whether it distinguishes a stopped container from an incorrect host port.
5. Repeat the cleanup steps using the same container name. Flag any instruction that might affect unrelated containers.

## How I maintain this portfolio

I keep the page text in Markdown, navigation in YAML and presentation in CSS. This lets me review a change to an instruction without searching through layout code.

From the project root, with the Python environment active, I use these checks before a commit.

```powershell
git status --short
python -m mkdocs build --strict
git diff --check
```

I review new files separately because an ordinary Git diff omits untracked files. Then I preview the affected page in both themes and follow its links. A successful build alone cannot confirm that a reader can finish the task.

---

[All work samples](../portfolio.md)
