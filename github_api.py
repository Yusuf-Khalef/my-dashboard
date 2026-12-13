import requests
from collections import Counter
from cache import get_cache, set_cache
import os 


def get_github_data(username):
    cached = get_cache(f"username: {username}")
    if cached is not None:
        return cached
    try:
        response = requests.get(f"https://api.github.com/users/{username}", timeout=5)
    except requests.exceptions.RequestException:
        return None
    if response.status_code == 200:
        data = response.json()
        set_cache(f"username: {username}", data)
        return data
    return None
    
def get_github_repos(username):
    cached = get_cache(f"repos: {username}")
    if cached is not None:
        return cached
    try:
        response = requests.get(f"https://api.github.com/users/{username}/repos", timeout=5)
    except requests.exceptions.RequestException:
        return None
    if response.status_code == 200:
        data = response.json()
        set_cache(f"repos: {username}", data)
        return data
    return None

def get_language_stats(repos):
    if repos is None:
        return []
    if not repos:
        return []
    
    cached = get_cache(f"language_stats: {repos}")
    if cached is not None:
        return cached
    languages = [repo.get("language") for repo in repos if repo.get("language") is not None]
    counter_languages = Counter(languages)
    result = counter_languages.most_common()
    set_cache(f"language_stats: {repos}", result)
    return result

def get_github_username(token):
    response = requests.get(
        "https://api.github.com/user",
        headers={"Authorization": f"Bearer {token}"},
        timeout=5,
    )

    if response.status_code == 200:
        user_data = response.json()
        return user_data.get("login")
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