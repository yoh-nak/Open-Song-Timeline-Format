"""Read exact source and executable fingerprints for adapter evidence."""

from hashlib import sha256


def file_fingerprints(**paths):
    result = {}
    for field, path in paths.items():
        if path is not None:
            digest = sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            result[field] = digest.hexdigest()
    return result
