# CSE103 Lab — LAB 3: GitHub Collaboration & API Interaction

![Last Commit](https://img.shields.io/github/last-commit/sanjeevv17/cse103-lab-LAB3)
![Language](https://img.shields.io/badge/language-Python-blue)
![Status](https://img.shields.io/badge/status-active-brightgreen)

## Overview

This repository contains lab work for LAB 3 of the
Computer Fundamentals & Career Pathways (CSE103) course at
K.R. Mangalam University, Gurugram.

**Student:** Sanjeev Yadav (Roll No. 2601010320)
**Programme:** B.Tech CSE (Core), Batch 2026–2030

📄 **Full lab record (Q3.1–Q3.5):** [docs/lab-record.md](docs/lab-record.md)

## Repository Structure

```text
cse103-lab-LAB3/
+-- README.md               # Project documentation (this file)
+-- MARKDOWN_GUIDE.md       # Markdown syntax reference
+-- CHANGELOG.md            # Version history
+-- main.py                 # Primary Python script (API demo)
+-- users.json              # Sample API response used for analysis
+-- posts_user1.json        # Filtered API response (?userId=1)
+-- src/
|   +-- main.py             # Starter API client module
|   +-- script6_sysreport.sh# Bash system report script
+-- tests/
|   +-- test_main.py        # Placeholder unit test
+-- docs/
|   +-- setup.md            # Setup guide
|   +-- lab-record.md       # Full lab record (Q3.1-Q3.5)
+-- requirements.txt
+-- LICENSE
+-- .gitignore
```

## Skills Demonstrated

| Skill | Status |
|----------------------|-------------|
| Git initialisation | Completed |
| Meaningful commits | Completed |
| Remote push / pull | Completed |
| Markdown docs | Completed |
| API interaction | Completed |

## How to Run

```bash
git clone https://github.com/sanjeevv17/cse103-lab-LAB3.git
cd cse103-lab-LAB3
python3 main.py
```

`main.py` prints the project banner and fetches a public GitHub profile
(`sanjeevv17`) from the GitHub REST API, then summarises the response.

## API Practice

The lab also used `curl` and `jq` against [JSONPlaceholder](https://jsonplaceholder.typicode.com):

```bash
curl https://jsonplaceholder.typicode.com/posts/1 | jq .
curl https://jsonplaceholder.typicode.com/users > users.json
cat users.json | jq '.[] | {name: .name, city: .address.city}'
curl https://api.github.com/users/sanjeevv17 | jq '.name, .public_repos, .followers'
```

Observed results:

- `GET /posts/1` → HTTP 200, keys `userId`, `id`, `title`, `body`
- `GET /posts?userId=1` → 10 posts
- `GET /users` → 10 users
- `Content-Type: application/json`

## Key Learning Outcomes

- Configured Git identity and initialised local repositories
- Created atomic commits with Conventional Commit messages
- Pushed and pulled changes with a GitHub remote
- Authored structured Markdown documentation
- Consumed a REST API and analysed JSON with `jq` and Python

## References

- [Pro Git Book](https://git-scm.com/book/en/v2)
- [GitHub Skills](https://skills.github.com/)
- [Markdown Guide](https://www.markdownguide.org/)
- [JSONPlaceholder](https://jsonplaceholder.typicode.com/)
