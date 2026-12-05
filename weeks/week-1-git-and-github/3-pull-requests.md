# Part 3: Pull requests

[Week 1](README.md) › Part 3 of 4

Send your branch to GitHub, open a pull request, and merge it.

---

## 7. Push

**Official docs:** [*Pro Git*: Working with remotes](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes)

**What it is:** *"To push means to send your committed changes to a remote repository on GitHub.com."* ([GitHub glossary](https://docs.github.com/en/get-started/learning-about-github/github-glossary))

**In plain words:** your commits stay on your laptop until you push them to GitHub.

```
git push -u origin add-about-me
```
- `origin` is the name Git gives to your repo on GitHub.
- `-u origin add-about-me` creates the branch on GitHub and links it to yours. After this first time, `git push` is enough.

---

## 8. Pull requests

**Official docs:** [About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)

**What it is:** *"Pull requests are proposals to merge code changes into a project."* ([GitHub Docs](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests))

**In plain words:** a pull request says: *"Here is my change. Please check it, and add it to `main`."* It is where changes are reviewed, discussed and tested before they are accepted.

### Open it

1. Open https://github.com/gradsfoundry/foundry-demo in your browser. A yellow banner says **add-about-me had recent pushes**. Click **Compare & pull request**.
2. Write a description of your change, in one or two sentences: *"Adds an about-me page with my background and interests."*
3. Click **Create pull request**.
4. Open the **Files changed** tab. This is what a reviewer sees: every line you added.

### The automatic check

Within a minute, a comment appears on your pull request. It comes from the **grader**: it checks every pull request in your repo, the way automated checks run on every pull request at most companies.

```text
Safe to merge  ✅

Your progress
- Week 1: Git and GitHub: 1 of 3
  ✅ about-me.md has a heading and a few lines about you
  ⬜ notes.md: not there yet
  ⬜ .gitignore: not there yet
```
The first line says whether the pull request can be merged. Only two things block a merge: an empty description, or a secret committed to Git. Everything else is progress, and it is fine to merge unfinished work.

### Merge it

1. Click **Merge pull request**, then **Confirm merge**.
2. Click **Delete branch**. The branch's work is now in `main`, so the branch is no longer needed.

---

## 9. Pull

`main` on GitHub now has your change. `main` on your laptop does not yet. Switch to it, and bring it up to date:
```
git checkout main
git pull
```
**You'll see:** `Fast-forward`, and `about-me.md` in the list of changed files.

`git pull` downloads the latest changes from GitHub and applies them to your files. Run it every time you start new work, so you always build on the latest code.

You have now completed the loop you will use every day:

**branch → change → commit → push → pull request → merge → pull**

---

**Next: [Part 4: Working with the team](4-working-with-the-team.md)**
