# My Dashboard

A personal dashboard built with Flask. Log in with GitHub to see your profile, repositories, and a chart of your most-used programming languages, plus the current weather for any city.

**Live demo:** [https://yusuf-dashboard.onrender.com](https://your-service-name.onrender.com)
_(Hosted on a free plan, so the first load may take about a minute while the server wakes up.)_

![Dashboard screenshot](screenshot.png)

## Features

- **Log in with GitHub** using the OAuth 2.0 authorization code flow, including `state` verification to protect against forged callbacks
- **GitHub profile and repositories** pulled from the GitHub API for whoever is logged in
- **Language breakdown** calculated from your repos and shown as a doughnut chart
- **Weather by city** using the OpenWeatherMap API, with a search form
- **In-memory caching** with a 5-minute expiry, so repeat page loads don't hit the APIs every time
- **Error handling** for failed requests, missing data, and invalid cities, so a failure in one panel doesn't break the page
- **Unit tests** with pytest

## Tech stack

- **Backend:** Python, Flask, Jinja2
- **APIs:** GitHub REST API, OpenWeatherMap API
- **Frontend:** HTML, Pico.css, Chart.js
- **Libraries:** requests, python-dotenv, gunicorn
- **Testing:** pytest

## Project structure

```
my-dashboard/
├── app.py              # Flask routes and the OAuth login flow
├── github_api.py       # GitHub API calls and language statistics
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

Copy the example file and fill in the values:

```bash
cp .env.example .env
```

| Variable               | What it is                                             |
| ---------------------- | ------------------------------------------------------ |
| `GITHUB_CLIENT_ID`     | Client ID of your GitHub OAuth app                     |
| `GITHUB_CLIENT_SECRET` | Client secret of your GitHub OAuth app                 |
| `GITHUB_REDIRECT_URI`  | `http://127.0.0.1:5000/callback` for local development |
| `FLASK_SECRET_KEY`     | A random string used to sign session cookies           |
| `WEATHER_API_KEY`      | Your OpenWeatherMap API key                            |

**Create a GitHub OAuth app**

1. Go to GitHub → Settings → Developer settings → OAuth Apps → **New OAuth App**.
2. Set **Homepage URL** to `http://127.0.0.1:5000`.
3. Set **Authorization callback URL** to `http://127.0.0.1:5000/callback`.
4. Create the app, copy the **Client ID**, then click **Generate a new client secret** and copy it.

**Get a free OpenWeatherMap key**

1. Sign up at [openweathermap.org](https://openweathermap.org) and copy your key from the **My API keys** page.
2. New keys can take from several minutes up to a couple of hours to activate. Until then you'll get a `401` error.

**Generate a Flask secret key**

```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

### 4. Run the app

```bash
python3 app.py
```

Then open **http://127.0.0.1:5000** in your browser. Use `127.0.0.1`, not `localhost`, so it matches the OAuth callback URL.

## Running tests

```bash
python3 -m pytest
```

## Deployment

The app is deployed on Render with `gunicorn app:app` as the start command. For a deployed version, create a separate GitHub OAuth app whose callback URL is `https://<your-service>.onrender.com/callback`, and set the environment variables above in the host's dashboard instead of using a `.env` file.

## What I learned

- **Working with APIs and JSON:** how to send requests with `requests`, read status codes (200, 401, 403, 404), and pull data out of nested JSON responses. I also learned to return small, clean dictionaries instead of passing raw API responses around.
- **API keys and secrets:** how to keep keys in environment variables loaded from a `.env` file that's excluded from git, and why a `.env.example` file is committed instead.
- **The OAuth flow:** how the authorization code flow works from end to end: redirecting to the provider, the `state` parameter that prevents forged callbacks, exchanging a one-time code for an access token on the server, and calling an API with a bearer token. I also handled logout and revoked tokens.
- **Caching:** how to store API results with a timestamp to avoid repeated calls and rate limits, why failures shouldn't be cached, and why cache keys have to include things like the username or city.
- **Organizing code into modules:** separating routes from API logic, keeping each function focused on one job, and keeping Flask-specific code out of the API functions so they're easier to test.
- **Handling errors and failed requests:** using timeouts and `try/except` for network failures, and designing templates so each panel degrades gracefully instead of crashing the page.
- **Version control and testing:** committing small and often, and writing pytest tests that cover normal cases and edge cases like empty or `None` input.

## Future improvements

- A "view demo" mode so visitors can see a sample dashboard without logging in
- Use the OAuth token for GitHub data calls to get a higher rate limit and optionally include private repos
- A Spotify panel (I started with Spotify, but its developer access now requires Premium for the app owner, so I switched to GitHub OAuth)
- Public transit data using GTFS feeds
- A SQLite database to store history over time
- More tests, including mocked API calls
