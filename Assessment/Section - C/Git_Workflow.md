# Required Git workflow

Use the repository created in Section B Task 1. Copy the capstone source and requirements into that project, not a second nested Git repository.

The first three commits are described in Section B. Commit the requirements separately, then create a feature branch, add the menu and API code, push it and open a Pull Request on GitHub.

```bash
git add requirements.txt
git commit -m "build: add requests dependency"
git switch -c feature/live-pipeline
git add src/pipeline.py
git commit -m "feat: implement live restaurant pipeline"
git push -u origin feature/live-pipeline
```

Review and test the Pull Request, merge it into main using a merge commit, then update local main. Verify at least five meaningful commits and the merged PR. A real remote must be configured first. These are instructions, not evidence of completed local Git operations.
