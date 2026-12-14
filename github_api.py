import os
from collections import Counter

import requests

from cache import get_cache, set_cache


def _headers():
    token = os.getenv("GITHUB_TOKEN")
    return {"Authorization": f"Bearer {token}"} if token else {}


def get_github_data(username):
    cached = get_cache(f"username: {username}")
    if cached is not None:
        return cached

    try:
        response = requests.get(
            f"https://api.github.com/users/{username}",
            headers=_headers(),
            timeout=5,
        )
    except requests.exceptions.RequestException as e:
        print("get_github_data FAILED:", type(e).__name__, flush=True)
        return None

    if response.status_code == 200:
        data = response.json()
        set_cache(f"username: {username}", data)
        return data

    print("get_github_data non-200 status:", response.status_code, flush=True)
    return None


def get_github_repos(username):
    cached = get_cache(f"repos: {username}")
    if cached is not None:
        return cached

    try:
        response = requests.get(
            f"https://api.github.com/users/{username}/repos",
            headers=_headers(),
            timeout=5,
        )
    except requests.exceptions.RequestException as e:
        print("get_github_repos FAILED:", type(e).__name__, flush=True)
        return None

    if response.status_code == 200:
        data = response.json()
        set_cache(f"repos: {username}", data)
        return data

    print("get_github_repos non-200 status:", response.status_code, flush=True)
    return None


def get_language_stats(repos):
    if not repos:
        return []
    languages = [
        repo.get("language") for repo in repos if repo.get("language") is not None
    ]
    return Counter(languages).most_common()


def get_github_username(token):
    try:
        response = requests.get(
            "https://api.github.com/user",
            headers={"Authorization": f"Bearer {token}"},
            timeout=5,
        )
    except requests.exceptions.RequestException:
        return None

    if response.status_code == 200:
        return response.json().get("login")
    return None


def exchange_code(code):
    response = requests.post(
        "https://github.com/login/oauth/access_token",
        headers={"Accept": "application/json"},
        data={
            "client_id": os.getenv("GITHUB_CLIENT_ID"),
            "client_secret": os.getenv("GITHUB_CLIENT_SECRET"),
            "code": code,
            "redirect_uri": os.getenv("GITHUB_REDIRECT_URI"),
        },
        timeout=5,
    )

    if response.status_code == 200:
        data = response.json()
        return data.get("access_token")
    return None