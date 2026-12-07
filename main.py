"""CSE103 Lab 3 - GitHub Collaboration & API Interaction.

Entry point for the LAB 3 project. Prints the project banner and
demonstrates a public REST API call to the GitHub users endpoint.

Run:
    python3 main.py
"""

import json
import urllib.error
import urllib.request

GITHUB_USER = "sanjeevv17"
API_URL = f"https://api.github.com/users/{GITHUB_USER}"


def fetch_profile(url: str = API_URL) -> dict:
    """Return the JSON payload for a GitHub user profile."""
    request = urllib.request.Request(url, headers={"User-Agent": "cse103-lab-client"})
    with urllib.request.urlopen(request, timeout=10) as response:
        return json.loads(response.read().decode("utf-8"))


def main() -> None:
    print("CSE103 Lab 3 - Sanjeev Yadav (Roll No: 2601010320)")
    print("B.Tech CSE (Core) | K.R. Mangalam University, Gurugram")
    print()

    try:
        profile = fetch_profile()
    except (urllib.error.URLError, TimeoutError) as exc:
        print(f"API request failed: {exc}")
        return

    print("GitHub profile summary")
    print(f"  Name          : {profile.get('name')}")
    print(f"  Username      : {profile.get('login')}")
    print(f"  Public repos  : {profile.get('public_repos')}")
    print(f"  Followers     : {profile.get('followers')}")
    print(f"  Profile URL   : {profile.get('html_url')}")


if __name__ == "__main__":
    main()
