"""Local Lite conversion client using the Python SDK."""

import argparse
import json
from pathlib import Path
import sys

from . import LiteCollapseError, LiteConversionLocations, SdkError, convert_core_to_lite, convert_lite_to_core


def _limit(raw: str) -> int:
    try:
        value = int(raw)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("expected a nonnegative integer") from exc
    if not 0 <= value <= 9007199254740991:
        raise argparse.ArgumentTypeError("expected a nonnegative safe integer")
    return value


def _write_new(path: Path, data: bytes) -> None:
    with path.open("xb") as stream:
        stream.write(data)


def _write_report(path: Path, report: dict[str, object]) -> None:
    _write_new(path, (json.dumps(report, ensure_ascii=True, indent=2) + "\n").encode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Convert local OSTF Lite 1.0.0 and standalone Core 5.4.0 files.")
    parser.add_argument("direction", choices=("expand", "collapse"))
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path, help="New file to create: .ostf for expand, .ostfl for collapse.")
    parser.add_argument("--report", type=Path, help="Save a conversion report to a new file.")
    parser.add_argument("--max-input-bytes", type=_limit, default=16 * 1024 * 1024)
    parser.add_argument("--max-output-bytes", type=_limit, default=64 * 1024 * 1024)
    parser.add_argument("--max-events", type=_limit, default=250_000)
    args = parser.parse_args(argv)

    source = args.source.absolute()
    output = args.output.absolute()
    report_path = args.report.absolute() if args.report is not None else None
    try:
        candidates = (source, output) if report_path is None else (source, output, report_path)
        if len({path.resolve() for path in candidates}) != len(candidates):
            parser.error("source, output and report must be distinct paths")
        if output.exists():
            raise FileExistsError(f"output already exists: {output}")
        if report_path is not None and report_path.exists():
            raise FileExistsError(f"report already exists: {report_path}")
        raw = bytearray()
        with source.open("rb") as stream:
            while chunk := stream.read(min(64 * 1024, args.max_input_bytes - len(raw) + 1)):
                if len(chunk) > args.max_input_bytes - len(raw):
                    raise SdkError("SDK.RESOURCE_LIMIT", "Input exceeds the configured byte limit.")
                raw.extend(chunk)

        locations = None if report_path is None else LiteConversionLocations(source.as_uri(), output.as_uri())
        converter = convert_lite_to_core if args.direction == "expand" else convert_core_to_lite
        result = converter(raw, args.max_input_bytes, args.max_output_bytes, args.max_events, locations=locations)
        _write_new(output, result.output.copy_bytes())
        if report_path is not None and result.report is not None:
            try:
                _write_report(report_path, result.report)
            except OSError as exc:
                print(f"Conversion output saved to {output}; report write failed: {exc}", file=sys.stderr)
                return 1
    except LiteCollapseError as exc:
        print(f"{exc.diagnostic.code}: {exc.reason} at {exc.pointer or '/ (document root)'}", file=sys.stderr)
        if report_path is not None and exc.report is not None:
            try:
                _write_report(report_path, exc.report)
            except OSError as report_error:
                print(f"Report write failed: {report_error}", file=sys.stderr)
        return 1
    except SdkError as exc:
        print(f"{exc.diagnostic.code}: {exc}", file=sys.stderr)
        return 1
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
