# Part 2: Your first commit

[Week 1](README.md) › Part 2 of 4

Make a branch, change a file, and save the change in Git.

---

## 5. Branches

**Official docs:** [*Pro Git*: Branches in a nutshell](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell)

**What it is:** *"A branch is a parallel version of a repository. It is contained within the repository, but does not affect the primary or main branch allowing you to work freely without disrupting the "live" version."* ([GitHub glossary](https://docs.github.com/en/get-started/learning-about-github/github-glossary))

**In plain words:** `main` holds the team's accepted code. You never change it directly. Instead, you create a branch, make your change there, and ask for it to be added to `main`. In this team, as in most companies, GitHub does not allow anyone to push to `main`.

Create a branch for your first change:
```
git checkout -b add-about-me
```
**You'll see:** `Switched to a new branch 'add-about-me'`. The bottom-left corner of VS Code now shows `add-about-me`.

---

## 6. Commits

**Official docs:** [*Pro Git*: Recording changes](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)

**What it is:** *"A commit, or "revision", is an individual change to a file (or set of files)."* ([GitHub glossary](https://docs.github.com/en/get-started/learning-about-github/github-glossary))

**In plain words:** a saved snapshot of your work, with a short message that says what changed. Saving a file in VS Code is not enough; the change is only in Git's history once you commit it.

In VS Code, create a file called `about-me.md` (right-click the file list on the left, then **New File**). Write a few lines, and save with **Ctrl+S**:
```text
# About me

- I studied Computer Science at ...
- I would like to work on ...
```
`.md` files use **Markdown**, a simple way to format text: `#` makes a heading, `-` makes a list item. GitHub displays them nicely.

Ask Git what has changed:
```
git status
```
**You'll see:**
```text
Untracked files:
        about-me.md
```
*Untracked* means Git can see the file, but it is not part of the history yet.

Choose the file for your next commit:
```
git add about-me.md
```
Commit it, with a message:
```
git commit -m "Add about me"
```
**You'll see:** `1 file changed, 4 insertions(+)`.

See your history:
```
git log --oneline
```
**You'll see** your commit at the top, and the team's earlier commits below it.

### A good commit message

A commit message tells your team what the change does, in a few words: *"Add about me"*, *"Fix the order total"*, *"Add a health check"*. Avoid messages such as *"update"*, *"changes"* or *"final"*. In a year, nobody will know what they meant.

### See exactly what changed

Add one more line to `about-me.md` and save it. Then:
```
git diff
```
**You'll see** your new line, marked with `+`. `git diff` shows the exact lines you changed but have not yet committed. (If the output fills the screen, press **q** to leave.)

Commit it:
```
git add about-me.md
git commit -m "Add what I would like to work on"
```

---

**Next: [Part 3: Pull requests](3-pull-requests.md)**
