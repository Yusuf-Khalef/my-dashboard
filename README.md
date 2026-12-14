# My Dashboard

A personal dashboard built with Flask. Log in with GitHub to see your profile, repositories, and a chart of your most-used programming languages, plus the current weather for any city. A public demo mode shows a sample dashboard without logging in.

**Live demo:** [yusuf-dashboard.onrender.com/demo](https://yusuf-dashboard.onrender.com/demo)
_(Hosted on a free plan, so the first load may take about a minute while the server wakes up.)_

![Dashboard screenshot](screenshot.png)

## Features

- **Log in with GitHub** using the OAuth 2.0 authorization code flow, with `state` verification to protect against forged callbacks
- **GitHub profile and repositories** pulled from the GitHub API for whoever is logged in
- **Language breakdown** calculated from your repos and shown as a doughnut chart
- **Weather by city** using the OpenWeatherMap API, with a search form
- **Demo mode** at `/demo` that shows a sample dashboard with no login required
- **In-memory caching** with a 5-minute expiry, so repeat page loads don't hit the APIs every time
- **Error handling** for failed requests, missing data, and invalid cities, so a failure in one panel doesn't break the page
- **Unit tests** with pytest

## Tech stack

- **Backend:** Python, Flask, Jinja2, Gunicorn
- **APIs:** GitHub REST API, OpenWeatherMap API
- **Frontend:** HTML, Pico.css, Chart.js
- **Libraries:** requests, python-dotenv
- **Testing:** pytest
- **Hosting:** Render

## Project structure

```
my-dashboard/
├── app.py              # Flask routes and the OAuth login flow
├── github_api.py       # GitHub API calls, OAuth helpers, language statistics
├── weather_api.py      # OpenWeatherMap API calls
├── cache.py            # Simple in-memory cache with expiry
├── templates/
│   ├── index.html      # Dashboard page
│   └── landing.html    # Logged-out landing page
├── tests/
│   └── test_github_api.py
├── requirements.txt
└── .env.example
```

## Setup

### 1. Clone the repo and create a virtual environment

```bash
git clone https://github.com/Yusuf-Khalef/my-dashboard.git
cd my-dashboard
python3 -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create your `.env` file

```bash
cp .env.example .env
```

| Variable               | What it is                                                                                                 |
| ---------------------- | ---------------------------------------------------------------------------------------------------------- |
| `GITHUB_CLIENT_ID`     | Client ID of your GitHub OAuth app                                                                         |
| `GITHUB_CLIENT_SECRET` | Client secret of your GitHub OAuth app                                                                     |
| `GITHUB_REDIRECT_URI`  | `http://127.0.0.1:5000/callback` for local development                                                     |
| `FLASK_SECRET_KEY`     | A random string used to sign session cookies                                                               |
| `WEATHER_API_KEY`      | Your OpenWeatherMap API key                                                                                |
| `GITHUB_TOKEN`         | Optional. A personal access token that raises the GitHub API rate limit from 60 to 5,000 requests per hour |

**Create a GitHub OAuth app**

1. Go to GitHub → Settings → Developer settings → OAuth Apps → **New OAuth App**.
2. Set **Homepage URL** to `http://127.0.0.1:5000`.
3. Set **Authorization callback URL** to `http://127.0.0.1:5000/callback`.
4. Create the app, copy the **Client ID**, then generate a client secret and copy it.

**Get a free OpenWeatherMap key**

1. Sign up at [openweathermap.org](https://openweathermap.org) and copy your key from **My API keys**.
2. New keys can take from several minutes up to a couple of hours to activate. Until then you'll get a `401` error.

**Generate a Flask secret key**

```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

### 4. Run the app

```bash
python3 app.py
```

Open **http://127.0.0.1:5000** in your browser. Use `127.0.0.1`, not `localhost`, so it matches the OAuth callback URL.

## Running tests

```bash
python3 -m pytest
```

## Deployment

Deployed on Render with `gunicorn app:app` as the start command. For a deployed version, create a separate GitHub OAuth app whose callback URL is `https://<your-service>.onrender.com/callback`, and set the environment variables above in the host's dashboard instead of using a `.env` file.

## What I learned

- **Working with APIs and JSON:** sending requests with `requests`, reading status codes (200, 401, 403, 404), and pulling data out of nested JSON. I return small, clean dictionaries instead of passing raw API responses around.
- **API keys and secrets:** keeping keys in environment variables loaded from a `.env` file that git ignores, and committing a `.env.example` instead.
- **The OAuth flow:** redirecting to the provider, using the `state` parameter to prevent forged callbacks, exchanging a one-time code for an access token on the server, and calling an API with a bearer token. I also handled logout and revoked tokens.
- **Rate limits and debugging in production:** my demo worked locally but failed on the host because unauthenticated GitHub requests are capped at 60 per hour. I tracked it down with server logs and fixed it by sending a token with each request.
- **Caching:** storing API results with a timestamp to avoid repeated calls, not caching failures, and including things like the username or city in cache keys.
- **Organizing code into modules:** separating routes from API logic and keeping Flask-specific code out of the API functions so they're easier to test.
- **Handling errors and failed requests:** timeouts and `try/except` for network failures, and templates where each panel degrades gracefully instead of crashing the page.
- **Version control, testing, and deployment:** committing small and often, writing pytest tests for normal and edge cases, and deploying with Gunicorn and environment variables.

## Future improvements

- Use the OAuth token for GitHub data calls so private repos can be included
- A Spotify panel (I started with Spotify, but its developer access now requires Premium for the app owner, so I switched to GitHub OAuth)
- Public transit data using GTFS feeds
- A SQLite database to store history over time
- More tests, including mocked API calls
