"""Exchange save operation receipts between two SDK bindings using one SQLite file."""

from contextlib import closing
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from ostf_sdk import ByteSequence, SqliteEfficientCheckpointStorage


def main():
    folder = Path(__file__).resolve().parent
    source = folder.parent / "lyric-window" / "chorus.ostf"
    peer = folder / "sqlite-save-receipt.mjs"
    limit = 65536
    namespace = "shared-score"
    score = ByteSequence.capture(source.read_bytes(), limit)

    with TemporaryDirectory(prefix="ostf-receipt-interop-") as directory:
        database = Path(directory) / "shared.sqlite"
        subprocess.run(["node", str(peer), "write", str(database)], check=True)
        with closing(SqliteEfficientCheckpointStorage(database, limit)) as store:
            js_receipt = store.read_save_receipt(namespace, None, score.identify(), "save-js")
            assert (js_receipt.state, js_receipt.revision) == ("saved", "1")
            assert store.replace(namespace, None, score, "save-js") == js_receipt

            # The score stays byte-identical. Only the operation ID and base revision change.
            py_receipt = store.replace(namespace, js_receipt.revision, score, "save-python")
            assert (py_receipt.state, py_receipt.revision) == ("saved", "2")
            assert store.read_save_receipt(namespace, "1", score, "missing") is None
        subprocess.run(["node", str(peer), "verify", str(database)], check=True)
        with closing(SqliteEfficientCheckpointStorage(database, limit)) as store:
            assert store.read(namespace).revision == py_receipt.revision
    print("PASS: JavaScript and Python exchanged operation receipts without reapplying either save")


if __name__ == "__main__":
    main()
