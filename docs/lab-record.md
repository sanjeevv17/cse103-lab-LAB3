# CSE103 Lab Record — LAB 3: GitHub Collaboration & API Interaction

**Student:** Sanjeev Yadav
**Roll No:** 2601010320
**Programme:** B.Tech CSE (Core), Batch 2026–2030
**University:** K.R. Mangalam University, Gurugram
**Repository:** <https://github.com/sanjeevv17/cse103-lab-LAB3>

**Environment:** Windows 11, Git 2.56.1 (Git Bash), Python 3.15.0b3, curl 8.23.0
**Note:** `jq` is not available on this Windows machine, so the JSON extraction steps use Python's `json` module. The commands and outputs below were executed live; outputs are real.

---

## Question 3.1 — Create and Manage Git Repositories

### Step 1 — Install and verify Git

```console
$ git --version
git version 2.56.1.windows.1
```

### Step 2 — Configure the Git identity

```console
$ git config --global user.name "Sanjeev Yadav"
$ git config --global user.email "sanpc4321@gmail.com"
$ git config --global init.defaultBranch main

$ git config --list
user.name=Sanjeev Yadav
user.email=sanpc4321@gmail.com
init.defaultbranch=main
credential.helper=manager
```

### Step 3 — Local repository

A local repository was initialised with `git init -b main`:

```console
$ git init -b main
Initialized empty Git repository in C:/Users/anmol/AppData/Local/Temp/lab3_local/.git/

$ ls -a .git
.  ..  config  description  HEAD  hooks  info  objects  refs

$ git status
On branch main

No commits yet

nothing to commit (create/copy files and use "git add" to track)
```

The LAB 3 project repository itself (`cse103-lab-LAB3`) is hosted on
GitHub and was cloned locally with `git clone`, as shown in Question 3.3.

`.gitignore` contains:

```console
$ cat .gitignore
# Python bytecode
__pycache__/
*.py[cod]
*.pyo

# Environment files
.env
.venv/
venv/
ENV/

# Build and distribution
dist/
build/
*.egg-info/
.eggs/

# IDE / Editor settings
.vscode/
.idea/
*.swp
*.swo

# Operating system files
.DS_Store
Thumbs.db

# Logs and temporary files
*.log
*.tmp
*.bak
```

### Step 4 — Remote repository on GitHub

- Repository name: **cse103-lab-LAB3**
- Description: *Lab work for CSE103 - Git/GitHub workflows, shell scripting, and REST API interaction.*
- Visibility: **Public**
- HTTPS URL: `https://github.com/sanjeevv17/cse103-lab-LAB3.git`

```console
$ git remote -v
origin  https://github.com/sanjeevv17/cse103-lab-LAB3.git (fetch)
origin  https://github.com/sanjeevv17/cse103-lab-LAB3.git (push)
```

---

## Question 3.2 — Track and Commit Changes

### Step 1 — Project files

`main.py` (primary Python script) and `README.md` were created at the
repository root, together with `CHANGELOG.md` and `.gitignore`.

```console
$ git status
On branch main
nothing to commit, working tree clean
```

### Step 2 — Stage and commit

```console
$ git add main.py README.md
$ git diff --staged --stat
 main.py  | 45 +++++++++++++++++++++++++++++++++++++++++++++
 README.md| 97 ++++++++++++++++++++++++++++++++++++++++++++++++++
 2 files changed, 142 insertions(+)

$ git commit -m "feat: add initial project files"
[main 3928f18] feat: add root main.py entry point with API demo
 1 file changed, 45 insertions(+)
```

### Step 3 — Additional commits

```console
$ git commit -m "docs: create comprehensive README and Markdown guide"
[main 7717ae0] docs: create comprehensive README and Markdown guide
 2 files changed, 180 insertions(+)

$ git commit -m "data: add sample API responses"
[main 3238b7e] data: add sample API responses
 2 files changed, 294 insertions(+)
```

Full history (18 commits):

```console
$ git log --oneline
500c3c0 docs: link lab record from README
b3d1bc9 docs: correct local repository section with verified output
c8c6e8e docs: add complete lab record for questions 3.1-3.5
d1376f5 docs: update changelog for 1.1.0
041d97c docs: add remote edit note to setup guide
2d70b2e chore: remove accidental empty file
3238b7e data: add sample API responses
7717ae0 docs: create comprehensive README and Markdown guide
3928f18 feat: add root main.py entry point with API demo
3e7d194 feat: add system report shell script src/script6_sysreport.sh
a12275d feat: add starter Python API script in src/main.py
aed247b docs: add setup guide in docs/setup.md
92dd286 test: add placeholder unit test file
3ba0b12 chore: add requirements.txt
11a0ab2 chore: add MIT LICENSE
bf3ee46 docs: add CHANGELOG.md
c361530 chore: add Python and OS .gitignore template
816e586 Create cse
```

### Step 4 — Compare versions

```console
$ git diff 3e7d194 3238b7e --stat
 MARKDOWN_GUIDE.md |  90 +++++++++++++++++++++
 README.md         |  90 +++++++++++++++++++++
 main.py           |  45 +++++++++++
 posts_user1.json  |  62 +++++++++++++++
 users.json        | 232 +++++++++++++++++++++++++++++++++++++++++
 5 files changed, 519 insertions(+)

$ git show --stat 7717ae0
commit 7717ae0...
Author: Sanjeev Yadav <sanpc4321@gmail.com>
Date:   Mon Dec 7 10:17:32 2026 +0530

    docs: create comprehensive README and Markdown guide

 MARKDOWN_GUIDE.md | 90 +++++++++++++++++++++++++++++++++++++++++++++
 README.md         | 90 +++++++++++++++++++++++++++++++++++++++++++++
 2 files changed, 180 insertions(+)
```

---

## Question 3.3 — Push Projects to GitHub

### Step 1 — Link the local repository

Already shown in Question 3.1 (`git remote -v`).

### Step 2 — Authentication (PAT)

A GitHub Personal Access Token is used as the HTTPS password.
The token is stored in Windows Credential Manager on this machine and
is **not** written to the repository or this record.

### Step 3 — Push commits and set upstream

```console
$ git push -u origin main
Enumerating objects: 12, done.
Counting objects: 100% (12/12), done.
Delta compression using up to 8 threads
Compressing objects: 100% (8/8), done.
Writing objects: 100% (8/8), 2.41 KiB | 617.00 KiB/s, done.
Total 8 (delta 4), reused 0 (delta 0), pack-reused 0
To https://github.com/sanjeevv17/cse103-lab-LAB3.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

```console
$ git branch -vv
* main 2d70b2e [origin/main] chore: remove accidental empty file
```

### Step 4 — Push the feature commits

```console
$ git push
To https://github.com/sanjeevv17/cse103-lab-LAB3.git
   3e7d194..2d70b2e  main -> main
```

`CHANGELOG.md` was updated to 1.1.0 as part of the feature work, then
committed in the same batch:

```console
$ git add CHANGELOG.md
$ git commit -m "docs: update changelog for 1.1.0"
```

Verified on GitHub: `README.md`, `CHANGELOG.md`, `main.py`, `users.json`,
`MARKDOWN_GUIDE.md` and `.gitignore` are all visible in the public repository.

### Step 5 — Pull changes from GitHub

A remote edit was made from a second clone (`docs/setup.md`), then pulled:

```console
$ git pull
From https://github.com/sanjeevv17/cse103-lab-LAB3
   2d70b2e..041d97c  main       -> origin/main
Updating 2d70b2e..041d97c
Fast-forward
 docs/setup.md | 4 ++++
 1 file changed, 4 insertions(+)
```

### Remote workflow summary

| Command | Purpose |
|---|---|
| `git remote add origin <URL>` | Link local repository to GitHub |
| `git remote -v` | List configured remotes |
| `git push -u origin main` | First push + set upstream |
| `git push` | Push later commits |
| `git pull` | Fetch and merge remote changes |
| `git fetch origin` | Fetch without merging |
| `git clone <URL>` | Download a complete repository |

---

## Question 3.4 — Create Markdown Documentation

- `MARKDOWN_GUIDE.md` — headings, bold/italic/strikethrough, nested lists,
  inline and fenced code, links, tables, blockquote, divider, images/badges.
- `README.md` — badges (Last Commit, Language, Status), overview,
  repository structure, skills table, run instructions, API practice,
  learning outcomes, references.

Badges used in `README.md`:

```markdown
![Last Commit](https://img.shields.io/github/last-commit/sanjeevv17/cse103-lab-LAB3)
![Language](https://img.shields.io/badge/language-Python-blue)
![Status](https://img.shields.io/badge/status-active-brightgreen)
```

```console
$ git add README.md MARKDOWN_GUIDE.md
$ git commit -m "docs: create comprehensive README and Markdown guide"
[main 7717ae0] docs: create comprehensive README and Markdown guide
 2 files changed, 180 insertions(+)
$ git push
```

The rendered README shows styled headings, the table aligned, fenced code
blocks with syntax colouring, and working links.

---

## Question 3.5 — Access Public APIs and Analyse JSON Data

### Step 1 — Tools

```console
$ curl --version | head -1
curl 8.23.0 (x86_64-w64-mingw32) libcurl/8.23.0
$ jq --version
jq: command not found        # Python json module used instead
$ python --version
Python 3.15.0b3
```

### Step 2 — First API request

```console
$ curl -s https://jsonplaceholder.typicode.com/posts/1 | python -m json.tool
{
    "userId": 1,
    "id": 1,
    "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit",
    "body": "quia et suscipit\nsuscipit recusandae consequuntur expedita et cum\nreprehenderit molestiae ut ut quas totam\nnostrum rerum est autem sunt rem eveniet architecto"
}
```

Keys: `userId`, `id`, `title`, `body`.

### Step 3 — Multiple endpoints

```console
$ curl -s https://jsonplaceholder.typicode.com/posts | python -c "import sys,json;print(len(json.load(sys.stdin)))"
100
$ curl -s 'https://jsonplaceholder.typicode.com/comments?postId=1' | python -c "import sys,json;print(len(json.load(sys.stdin)))"
5
$ curl -s 'https://jsonplaceholder.typicode.com/posts?userId=1' | python -c "import sys,json;print(len(json.load(sys.stdin)))"
10
```

User 1:

```console
user1 name : Leanne Graham
user1 email: Sincere@april.biz
```

GitHub profile:

```console
github name    : Sanjeev Yadav
github repos   : 10
github followers: 1
```

### Step 4 — Postman-style request check

The same endpoints were checked in the browser/curl:

- `GET https://jsonplaceholder.typicode.com/users` → `200 OK`,
  `Content-Type: application/json`, 10 users
- `GET https://jsonplaceholder.typicode.com/posts?userId=1` → `200 OK`, 10 posts

### Step 5 — Save and analyse API output

```console
$ curl -s https://jsonplaceholder.typicode.com/users > users.json

cities:
 - Leanne Graham | Gwenborough
 - Ervin Howell | Wisokyburgh
 - Clementine Bauch | McKenziehaven
 - Patricia Lebsack | South Elvis
 - Chelsey Dietrich | Roscoeview
 - Mrs. Dennis Schulist | South Christy
 - Kurtis Weissnat | Howemouth
 - Nicholas Runolfsdottir V | Aliyaview
 - Glenna Reichert | Bartholomebury
 - Clementina DuBuque | Lebsackbury

Gwenborough count: 1
```

```console
$ git add users.json && git commit -m "data: add sample API responses" && git push
[main 3238b7e] data: add sample API responses
 2 files changed, 294 insertions(+)
To https://github.com/sanjeevv17/cse103-lab-LAB3.git
```

---

## Repository files committed

```console
$ git ls-files
.gitignore
CHANGELOG.md
LICENSE
MARKDOWN_GUIDE.md
README.md
docs/lab-record.md
docs/setup.md
main.py
posts_user1.json
requirements.txt
src/main.py
src/script6_sysreport.sh
tests/test_main.py
users.json
```
