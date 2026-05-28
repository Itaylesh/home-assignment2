"""
Translation backend.

Live mode   — uses deep-translator (Google Translate free endpoint, no API key).
Demo mode   — returns hardcoded translations; fully offline, zero dependencies.
"""

from __future__ import annotations

from typing import Literal

LanguageCode = Literal["en", "fr", "he"]

# ---------------------------------------------------------------------------
# Demo translations — hardcoded phrase bank for offline / CI use
# ---------------------------------------------------------------------------

_DEMO_PHRASES: dict[str, dict[str, str]] = {
    "One for all and all for one": {
        "fr": "Un pour tous, tous pour un",
        "he": "אחד בשביל כולם, כולם בשביל אחד",
        "en_back": "One for everyone, everyone for one",
    },
    "The quick brown fox jumps over the lazy dog": {
        "fr": "Le rapide renard brun saute par-dessus le chien paresseux",
        "he": "השועל החום המהיר קופץ מעל הכלב העצלן",
        "en_back": "The fast brown fox jumps over the lazy dog",
    },
    "To be or not to be, that is the question": {
        "fr": "Être ou ne pas être, telle est la question",
        "he": "להיות או לא להיות, זו השאלה",
        "en_back": "To be or not to be, that is the question",
    },
}

_DEMO_STEP_MAP: dict[tuple[str, str], int] = {
    ("en", "fr"): 0,   # en→fr  uses "fr"
    ("fr", "he"): 1,   # fr→he  uses "he"
    ("he", "en"): 2,   # he→en  uses "en_back"
}

_DEMO_KEY_MAP: dict[tuple[str, str], str] = {
    ("en", "fr"): "fr",
    ("fr", "he"): "he",
    ("he", "en"): "en_back",
}


def _demo_translate(text: str, source: LanguageCode, target: LanguageCode) -> str:
    """Return a hardcoded translation for known demo phrases."""
    key = (source, target)
    phrase_key = _DEMO_KEY_MAP.get(key)
    if phrase_key is None:
        raise ValueError(f"Demo mode: unsupported language pair {source}→{target}")

    # Look up by the *first* language value in the phrase bank (always English original)
    # We need to find the phrase bank entry that matches this step's input.
    for _orig, translations in _DEMO_PHRASES.items():
        # Check all three possible input values
        for _k, _v in translations.items():
            if _v == text:
                result = translations.get(phrase_key)
                if result:
                    return result

    # Fallback for the original English lookup
    if source == "en":
        entry = _DEMO_PHRASES.get(text)
        if entry and phrase_key in entry:
            return entry[phrase_key]

    # No match — return a labelled placeholder so the chain doesn't break
    return f"[DEMO: {source}→{target} translation of: {text}]"


def translate(
    text: str,
    source: LanguageCode,
    target: LanguageCode,
    demo: bool = False,
) -> str:
    """
    Translate *text* from *source* language to *target* language.

    Parameters
    ----------
    text   : The input text to translate.
    source : ISO 639-1 source language code ('en', 'fr', 'he').
    target : ISO 639-1 target language code ('en', 'fr', 'he').
    demo   : If True, use hardcoded demo translations (offline mode).

    Returns
    -------
    The translated string.
    """
    if source == target:
        return text

    if demo:
        return _demo_translate(text, source, target)

    # Live mode — deep-translator wraps Google Translate's free endpoint
    try:
        from deep_translator import GoogleTranslator  # type: ignore[import]

        # Google Translate uses 'iw' for Hebrew (not the ISO 639-1 'he').
        _GOOGLE_CODE = {"he": "iw"}
        google_source = _GOOGLE_CODE.get(source, source)
        google_target = _GOOGLE_CODE.get(target, target)

        translator = GoogleTranslator(source=google_source, target=google_target)
        result: str = translator.translate(text)
        return result
    except Exception as exc:
        raise RuntimeError(
            f"Translation failed ({source}→{target}): {exc}\n"
            "Tip: run with --demo for offline mode."
        ) from exc
