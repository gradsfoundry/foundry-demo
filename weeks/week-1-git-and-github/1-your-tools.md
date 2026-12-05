# Part 1: Your tools

[Week 1](README.md) › Part 1 of 4

Install the tools you will use every day, and get your repo onto your laptop.

---

## 1. VS Code and the terminal

**Official docs:** [Getting started with VS Code](https://code.visualstudio.com/docs/getstarted/getting-started), [Terminal basics](https://code.visualstudio.com/docs/terminal/basics)

**What it is:** *"Visual Studio Code is a code editor for any language."* ([VS Code docs](https://code.visualstudio.com/docs/getstarted/what-is-vscode))

**In plain words:** the app where you write code. It also has a built-in **terminal**: a panel where you type commands and the computer replies.

Install it from [code.visualstudio.com](https://code.visualstudio.com/). Open it, then open the terminal with **Terminal → New Terminal**.

Every grey box in this guide is a command to type in that terminal, followed by **Enter**. Try one:
```
pwd
```
**You'll see** the folder you are in, for example `C:\Users\Alex`. `pwd` means *print working directory*.

---

## 2. GitHub

**Official docs:** [About GitHub and Git](https://docs.github.com/en/get-started/start-your-journey/about-github-and-git)

**What it is:** *"GitHub is a platform that supports your entire software development process, from planning work to deploying and operating software."* ([GitHub Docs](https://docs.github.com/en/get-started/start-your-journey/about-github-and-git))

**In plain words:** where your team's code lives online, and where changes are proposed, checked and accepted. Your GitHub profile is also your public record as an engineer.

Sign up at [github.com/signup](https://github.com/signup) with your **personal** email address, not your college one: you will keep this account for your whole career. Choose a professional username, such as your first and last name.

---

## 3. Git

**Official docs:** [*Pro Git*](https://git-scm.com/book/en/v2), the official Git book

**What it is:** *"Git is a version control system that tracks changes to files."* ([GitHub Docs](https://docs.github.com/en/get-started/start-your-journey/about-github-and-git))

**In plain words:** Git keeps every version of your code on your laptop, so you can see what changed, when, and go back. GitHub keeps a shared copy online.

Install it from [git-scm.com/downloads](https://git-scm.com/downloads), with the default options. Then close VS Code completely and open it again, so the terminal finds Git.
```
git --version
```
**You'll see:** `git version 2.56.1.windows.2` (or newer).

Tell Git who you are. It records this on every change you save:
```
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```
Replace `Your Name` with your name, and `your-email@example.com` with the email address of your GitHub account.

---

## 4. Your repo

**Official docs:** [About repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories)

**What it is:** a repository is *"a place where you can store your code, your files, and each file's revision history."* ([GitHub Docs](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories))

**In plain words:** your project folder, together with its full history. Yours has already been created: **https://github.com/gradsfoundry/foundry-demo**

### Accept the invitation

You have received an email inviting you to the **gradsfoundry** organisation on GitHub. Open it and click **Join**. You can now make changes to your repo.

### Sign in from the terminal

The **GitHub CLI** (`gh`) is GitHub's command-line tool. You will use it to sign your laptop in to GitHub, so Git can send your work there.

Install it from [cli.github.com](https://cli.github.com/), then close and reopen VS Code.
```
gh auth login
```
Choose **GitHub.com**, then **HTTPS**, then **Yes**, then **Login with a web browser**, and follow the steps in the browser.
```
gh auth status
```
**You'll see:** `Logged in to github.com account your-username`, with your GitHub username.

### Clone your repo

**Cloning** downloads a repo, with its whole history, to your laptop.
```
cd ~
git clone https://github.com/gradsfoundry/foundry-demo
cd foundry-demo
code .
```
- `cd ~` moves to your home folder.
- `git clone` downloads the repo into a new folder.
- `cd foundry-demo` moves into that folder.
- `code .` opens the folder in VS Code.

A new VS Code window opens, showing your repo's files. Open a terminal in this window, and work here from now on.
```
ls
```
**You'll see** the files in your repo, including `README.md` and the `weeks` folder.

---

**Next: [Part 2: Your first commit](2-your-first-commit.md)**
