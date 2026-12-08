# Git and GitHub

<img src="https://git-scm.com/images/logos/downloads/Git-Icon-1788C.png" alt="Git logo" width="60">

---

## What is version control?

**Version control** is a system that records changes to your files over time. Instead of saving copies like `script_final_v2_REAL.py`, you keep one file and a full history of every change.

| Benefit | What it means for you |
|---|---|
| **History** | See what changed, when, and why |
| **Undo** | Go back to any earlier version |
| **Backup** | Your work is stored online, not only on your computer |
| **Collaboration** | Several people can work on the same project |
| **Portfolio** | Employers can see your code and how you work |

---

## Git vs GitHub

| | Git | GitHub |
|---|---|---|
| **What it is** | A tool that tracks changes | A website that stores Git projects online |
| **Where it runs** | On your computer | In your web browser |
| **Made by** | Open source community | GitHub (owned by Microsoft) |

Git works without GitHub, but GitHub makes it easy to back up and share your work.

---

## Key terms

| Term | Meaning |
|---|---|
| **Repository (repo)** | A project folder whose history of changes is tracked |
| **Local** | The copy of a repo on your computer |
| **Remote** | The copy of a repo on GitHub |
| **Commit** | A saved snapshot of your changes, with a short message describing them |
| **Push** | Upload your commits from your computer to GitHub |
| **Pull** | Download new commits from GitHub to your computer |
| **Fork** | Your own copy of someone else's repo, on GitHub |
| **Clone** | A copy of a repo downloaded to your computer |
| **README** | A file (`README.md`) that explains what a repo is and how to use it |

---

## Anatomy of a repository

Every repo on GitHub has the same main parts:

- **File list:** the folders and files in the project
- **README:** shown below the file list; the front page of the project
- **Commits:** the full history of changes, each with a message, an author, and a date
- **Commit message:** a short description of what changed, such as `Add buffer step to workflow`

Look around these repositories:

- [python/cpython](https://github.com/python/cpython): the source code of Python itself
- [Esri/arcpy](https://github.com/Esri/arcpy): Esri's ArcPy resources
- [Esri/arcgis-python-api](https://github.com/Esri/arcgis-python-api): Esri's Python API for ArcGIS
- [qgis/QGIS](https://github.com/qgis/qgis): the source code of QGIS, an open-source desktop GIS

For each one, read the README, open a folder, and click the commit count to see the history.

---

## Install Git

VS Code has buttons for Git, but it does not include Git itself.

1. Download Git for Windows from [git-scm.com](https://git-scm.com/downloads)
2. Run the installer and accept the defaults
3. Restart VS Code

---

## Create a GitHub account

1. Go to [github.com](https://github.com) and sign up
2. **Email:** use a personal email. You can add more emails (your university email) later in **Settings → Emails**
3. **Username:** choose a professional one based on your name (for example, `firstname-lastname`). Avoid casual names; this username may appear on job applications
4. **Security:** use a strong password, turn on two-factor authentication (**Settings → Password and authentication**), and save your recovery codes somewhere safe

If you already have a GitHub account, you can keep using it.

---

## Keep your email private

Every commit records an email address. If your repo is public, anyone can see it. Set this up **before** your first commit.

1. On GitHub, go to **Settings → Emails**
2. Check **Keep my email addresses private**
3. Check **Block command line pushes that expose my email**
4. Copy your **noreply** address shown on that page. It looks like `12345678+username@users.noreply.github.com`

---

## Tell Git who you are

In VS Code, open the terminal (**View → Terminal**) and run these two lines, using your own name and your noreply address:

```
git config --global user.name "Your Name"
git config --global user.email "12345678+username@users.noreply.github.com"
```

You only need to do this once per computer.

---

## Fork a repository

1. Open the repo on GitHub
2. Click **Fork** in the top-right corner
3. Click **Create fork**

The fork now appears under your account as `your-username/repo-name`.

---

## Clone your fork in VS Code

1. Press `Ctrl+Shift+P` to open the Command Palette
2. Type **Git: Clone** and choose **Clone from GitHub**
3. Sign in to GitHub when asked
4. Choose your fork from the list
5. Choose a folder on your computer to save it in
6. Click **Open** when VS Code asks

Avoid saving repos in a folder synced by OneDrive or another cloud service. Syncing can conflict with Git.

---

## What not to commit

- **Large data files** such as geodatabases, rasters, and shapefiles
- **Outputs** your code creates; they can be recreated by running the code
- **Passwords, keys, or personal information**

A file named `.gitignore` lists files and folders that Git should ignore.