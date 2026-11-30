"""Run the two published Daybreak peer examples against isolated installed packages."""
import base64
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

node, npm_consumer, python_site = sys.argv[1:]
sys.path.insert(0, str(Path(python_site).resolve()))
from ostf_sdk import OstfpLimits, SdkError, replace_candidate_score_title

def expect_invalid(receive, pairs, label):
    try:
        receive(pairs)
    except SdkError as exc:
        assert exc.diagnostic.code == "SDK.INVALID_STRUCTURE", (label, exc)
    except subprocess.CalledProcessError as exc:
        assert exc.stdout == b"" and b"SDK.INVALID_STRUCTURE" in exc.stderr, (label, exc.stderr)
    else:
        raise AssertionError(f"Accepted {label}")


workshop = Path(__file__).resolve().parents[1] / "examples/sdk/workshop"
with TemporaryDirectory(dir=npm_consumer) as directory:
    root = Path(directory)
    (root / "song").mkdir()
    shutil.copy(workshop / "song/variation.ostfp", root / "song")
    for name in ("exchange-pair.py", "exchange-peer.mjs"):
        shutil.copy(workshop / name, root)
    spec = importlib.util.spec_from_file_location("daybreak_peers", root / "exchange-pair.py")
    example = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(example)
    peer, identity, from_js, from_python = example.exchange(node)
    source = (root / "song/variation.ostfp").read_bytes()
    for pairs, receive in (
        (from_js, lambda p: example.receive_in_python(identity, p)),
        (from_python, lambda p: example.receive_in_js(peer, identity, p)),
    ):
        last, first = pairs
        assert receive([last, last, first]) == source, "retry changed project"
        damaged = json.loads(first[1])
        data = bytearray(base64.b64decode(damaged["payload"]["dataBase64"], validate=True))
        data[0] ^= 1
        damaged["payload"]["dataBase64"] = base64.b64encode(data).decode()
        for label, invalid in (
            ("missing range", [last]),
            ("reply to a different request", [last, (first[0], last[1])]),
            ("one changed byte", [last, (first[0], json.dumps(damaged).encode())]),
        ):
            expect_invalid(receive, invalid, label)

    # Keep the exact old reply bytes while the host publishes a new score title.
    limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=10)
    revised = replace_candidate_score_title(source, limits, "Daylight")["output"].copy_bytes()
    assert revised != source and len(revised) == len(source)
    (root / "song/variation.ostfp").write_bytes(revised)
    peer, revision, new_js, new_python = example.exchange(node)
    assert revision.byte_length == identity.byte_length and revision.sha256 != identity.sha256
    for old, current, receive in (
        (from_js, new_js, lambda p: example.receive_in_python(revision, p)),
        (from_python, new_python, lambda p: example.receive_in_js(peer, revision, p)),
    ):
        # Both requests use the same message ID and range, so only the blob identity tells them apart.
        archived, first = old[0], current[1]
        current_request = json.loads(current[0][0])
        archived_request = json.loads(archived[0])
        assert current_request["messageId"] == archived_request["messageId"]
        assert current_request["payload"]["offset"] == archived_request["payload"]["offset"]
        expect_invalid(receive, [archived, first], "retained range belongs to an earlier revision")
        expect_invalid(receive, [(current[0][0], archived[1]), first], "retained reply for the new request")
        assert receive(current) == revised, "fresh requests did not recover the selected revision"
print("Both receivers rejected stale same-length revisions and recovered the re-requested project.")
print("Both directions passed: reverse order, exact retry, missing range, wrong reply and corrupt content.")
