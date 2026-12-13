from github_api import get_language_stats


def test_normal_repos():
    repos = [
        {"language": "Python"},
        {"language": "Java"},
        {"language": "Python"},
        {"language": "JavaScript"},
        {"language": "Python"},
    ]

    result = get_language_stats(repos)

    assert result == [
        ("Python", 3),
        ("Java", 1),
        ("JavaScript", 1),
    ]


def test_none_languages():
    repos = [
        {"language": "Python"},
        {"language": None},
        {"language": "Java"},
        {"language": None},
        {"language": "Python"},
    ]

    result = get_language_stats(repos)

    assert result == [
        ("Python", 2),
        ("Java", 1),
    ]


def test_empty_repos():
    result = get_language_stats([])

    assert result == []


def test_none_input():
    result = get_language_stats(None)

    assert result == []
