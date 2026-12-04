"""Starter script for CSE103 Lab 3 — GitHub Collaboration & API Interaction."""

import json
import urllib.request


def fetch_github_profile(username: str) -> dict:
    """Fetch public GitHub profile summary via REST API."""
    url = f"https://api.github.com/users/{username}"
    req = urllib.request.Request(url, headers={"User-Agent": "cse103-lab-client"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return {
        "name": data.get("name"),
        "login": data.get("login"),
        "public_repos": data.get("public_repos"),
        "html_url": data.get("html_url"),
    }


def main() -> None:
    print("CSE103 Lab 3 — Sanjeev Yadav (Roll No: 2601010320)")
    print("B.Tech CSE (Core) | K.R. Mangalam University, Gurugram")


if __name__ == "__main__":
    main()
