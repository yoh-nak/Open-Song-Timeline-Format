"""Paths shared by the GitHub reader editions and the public API generator."""

from pathlib import Path
from os.path import relpath

ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = {"en": "English", "ja": "日本語", "es": "Español", "zh": "简体中文"}
LANDINGS = dict(
    en=Path("README.md"),
    ja=Path("README.ja.md"),
    es=Path("docs/locales/es.md"),
    zh=Path("docs/locales/zh.md"),
)
GUIDES = Path("docs/guides")
READERS = Path("docs/read")
SIBLING_EDITIONS = {
    Path("docs/STUDIO_INTEGRATION.md"),
    Path("sdk/features/README.md"),
    Path("sdk/features/conversion.md"),
    Path("sdk/features/score.md"),
    Path("sdk/features/notation.md"),
    Path("sdk/features/effects.md"),
    Path("sdk/features/singing.md"),
    Path("sdk/features/pitch.md"),
    Path("sdk/features/analysis.md"),
    Path("sdk/features/hosts.md"),
    Path("sdk/features/network.md"),
    Path("sdk/features/compatibility.md"),
    Path("sdk/features/maturity.md"),
    Path("sdk/abi/README.md"),
    Path("docs/OVERVIEW.md"),
    Path("docs/MUSIC_GENERATION_ENGINE.md"),
    Path("sdk/reference/README.md"),
}
AUTHORED_MANUALS = {Path("sdk/portable-dsp/README.md")}
JAPANESE_DRAFTS = {
    Path("spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md"),
    Path("spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md"),
}


def edition(source, language):
    if source in JAPANESE_DRAFTS and language == "ja":
        return source
    if source in SIBLING_EDITIONS:
        return source if language == "en" else source.with_suffix(f".{language}.md")
    if source in LANDINGS.values():
        return LANDINGS[language]
    if source.is_relative_to(GUIDES):
        return GUIDES / language / source.name
    if source == Path("AGENTS.md"):
        return READERS / language / "repository-instructions.md"
    return READERS / language / source


def relative(page, target):
    return Path(relpath(ROOT / target, ROOT / page.parent)).as_posix()


def switcher(source, page):
    buttons = []
    for code, name in LANGUAGES.items():
        icon = relative(page, Path(f"docs/images/nav/lang-{code}.svg"))
        target_page = edition(source, code)
        target = relative(page, target_page)
        buttons.append(f"[![{name}]({icon})]({target})")
    return " ".join(buttons)
