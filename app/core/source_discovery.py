from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _folders(path):

    if not path.exists():
        return []

    return sorted(
        d.name
        for d in path.iterdir()
        if d.is_dir()
    )


def list_sources():

    return _folders(
        ROOT / "data" / "sources"
    )


def list_languages(source):

    return _folders(
        ROOT
        / "data"
        / "sources"
        / source
    )


def list_versions(source, language):

    return _folders(
        ROOT
        / "data"
        / "sources"
        / source
        / language
    )


def has_versions(source, language):

    return len(
        list_versions(source, language)
    ) > 0