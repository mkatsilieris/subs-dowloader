"""Constants and default configuration."""

VIDEO_EXTENSIONS = {".mp4", ".mkv", ".avi", ".mov"}

DEFAULT_LANGUAGES = ["eng", "ell"]

SUBS_FOLDER_NAME = "subs"

OPENSUBTITLES_BASE_URL = "https://api.opensubtitles.com/api/v1"

# Language code display mapping (for subtitle filenames)
LANGUAGE_DISPLAY = {
    "eng": "ENG",
    "ell": "GR",
}

# Other spellings the user may type. Internally we use the ISO 639-2 code.
LANGUAGE_ALIASES = {
    "en": "eng",
    "el": "ell",
    "gr": "ell",
    "gre": "ell",
}

# The OpenSubtitles API speaks ISO 639-1 ("en", "el"), not the three-letter codes.
OPENSUBTITLES_LANGUAGES = {
    "eng": "en",
    "ell": "el",
}


def normalize_language(code: str) -> str:
    """Return the internal code of a language ("EL", "gre" -> "ell"). Unknown codes pass through."""
    code = code.strip().lower()
    return LANGUAGE_ALIASES.get(code, code)


# OpenSubtitles hash constants
HASH_CHUNK_SIZE = 65536  # 64KB
