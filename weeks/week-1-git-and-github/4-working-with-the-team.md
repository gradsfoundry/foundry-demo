# Part 4: Working with the team

[Week 1](README.md) › Part 4 of 4

Keep files out of Git that don't belong there, and practise the loop on your own.

---

## 10. Files that never go into Git

Some files should never be committed:
- **secrets**, such as passwords and API keys. Anything committed to Git stays in its history, even if you delete the file later.
- **generated files**, such as installed packages, which anyone can recreate.

A file called `.gitignore` lists what Git should ignore.

```
git checkout -b add-gitignore
```
Create `.gitignore` at the top of your repo (next to `README.md`):
```text
# Secrets: never commit them
.env

# Python: installed packages and generated files
.venv/
__pycache__/
*.db
```
Lines starting with `#` are comments. You will meet each of these files in the coming weeks.

Commit and push it:
```
git add .gitignore
git commit -m "Add a .gitignore"
git push -u origin add-gitignore
```
Open a pull request with a description, wait for the check, and merge it. Then:
```
git checkout main
git pull
```

---

## 11. On your own: your notes

Practise the whole loop without step-by-step instructions. Create a branch, add a file called `notes.md` with at least three things you learned this week, each on its own line starting with `- `, and merge it through a pull request.

For example:
```text
# Week 1 notes

- A commit is a snapshot of my work, with a message.
- I never work on main: I make a branch, then open a pull request.
- git pull brings the latest changes from GitHub to my laptop.
```

When the check shows **Week 1: done**, you have finished this week.

---

## Week 1 complete

You have set up your tools and used the workflow every engineering team uses: branches, commits, pull requests, automatic checks and merges.

### Interview questions

**What is the difference between Git and GitHub?**
Git is the version control tool on my laptop; it tracks every change. GitHub hosts the shared copy online, and adds pull requests, reviews and automation.

**What is a branch, and why not work on `main` directly?**
A branch is a separate line of work. `main` holds the accepted code, so changes are made on a branch and only merged once they are checked.

**What is a pull request?**
A request to merge a branch into `main`. It is where a change is reviewed and tested before it is accepted.

**What makes a good commit message?**
A short sentence saying what the change does, such as "Fix the order total", so anyone reading the history understands it.

---

**Next week: [Week 2: Your first service](../week-2-your-first-service/README.md)**
