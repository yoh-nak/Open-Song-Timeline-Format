"""Opt-in host resource policy. Never selected by a request header."""
from ._note_exchange import LIMIT

MIB = 1024 * 1024
ASSET_BYTES = 16 * MIB
MEDIA_BYTES = 64 * MIB
FRAME_BYTES = 76 * MIB
BUNDLE = "arrangement-zip@1"
DAW = "dawproject@1.0"
BUNDLE_PAIRS = ((BUNDLE, DAW), (DAW, BUNDLE))
PCM = ("wav@1", "flac@1", "aiff@1")


def limits(src, dst):
    if src == "svp@113" and dst == "ostf@6.0.0":
        return 8 * MIB, LIMIT
    if dst == "svp@113" and src in ("ostf@5.1.0", "ostf@5.2.0", "ostf@5.4.0", "ostf@6.0.0"):
        return LIMIT, 8 * MIB
    if (src, dst) in BUNDLE_PAIRS or (src, dst) in (
        ("ostfp@2.0.0", DAW), (DAW, "ostfp@2.0.0"), (DAW, "ostfp@1.2.0"), ("ostfp@1.2.0", DAW)
    ):
        return FRAME_BYTES, FRAME_BYTES
    if src in PCM and dst in PCM and src != dst:
        return ASSET_BYTES, ASSET_BYTES
    if src in ("ostfp@1.1.0", "ostfp@1.2.0", "ostfp@1.4.0", "ostfp@2.0.0"):
        return FRAME_BYTES, 8 * MIB if dst == "svp@113" else LIMIT
    if src in ("smf@0", "smf@1") and dst in ("ostf@6.0.0", "midi-events@1"):
        return ASSET_BYTES, ASSET_BYTES
    return LIMIT, LIMIT


def describe(routes, audio_codec):
    for src, dst in BUNDLE_PAIRS:
        routes.append(dict(source=src, target=dst, profile="arrangement-zip-v1",
                           options=["normalizeAudio", "resolveNotes", "resolveAudioLoops"] if src == DAW else [],
                           audioCodecInstalled=audio_codec, maxAssets=64, maxAssetBytes=ASSET_BYTES,
                           maxMediaBytes=MEDIA_BYTES, maxXmlBytes=LIMIT, maxModelBytes=2*LIMIT))
    for route in routes:
        incoming, outgoing = limits(route["source"], route["target"])
        route.update(maxInputBytes=incoming, maxOutputBytes=outgoing)
