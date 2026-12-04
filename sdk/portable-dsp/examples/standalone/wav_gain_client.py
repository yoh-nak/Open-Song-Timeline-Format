# SPDX-License-Identifier: MIT
"""Call the standalone WAV gain tool from an external Python process."""

import argparse
import json
import subprocess
import sys


class ToolError(Exception):
    def __init__(self, code):
        super().__init__(code)
        self.code = code


def invoke(tool, *arguments):
    try:
        completed = subprocess.run([tool, *arguments], capture_output=True, check=False)
    except OSError as error:
        raise ToolError("backend_unavailable") from error

    if completed.returncode != 0:
        try:
            payload = json.loads(completed.stderr)
        except ValueError:
            payload = None
        if (isinstance(payload, dict) and payload.get("errorVersion") == 1
                and isinstance(payload.get("code"), str) and payload["code"]):
            raise ToolError(payload["code"])
        raise ToolError("backend_failed")

    try:
        payload = json.loads(completed.stdout)
    except ValueError as error:
        raise ToolError("invalid_backend_response") from error
    if not isinstance(payload, dict):
        raise ToolError("invalid_backend_response")
    return payload


def discover(tool, operation="gain"):
    options = {
        "gain": ("--describe",),
        "inspect": ("--describe-inspection",),
        "extract": ("--json-errors", "--describe-extraction"),
        "normalize": ("--json-errors", "--describe-normalization"),
        "fade": ("--json-errors", "--describe-fade"),
        "downmix": ("--json-errors", "--describe-downmix"),
        "selectChannel": ("--json-errors", "--describe-channel-selection"),
        "invertPolarity": ("--json-errors", "--describe-polarity"),
        "joinStereo": ("--json-errors", "--describe-stereo-join"),
        "concatenate": ("--json-errors", "--describe-concatenation"),
        "reverse": ("--json-errors", "--describe-reverse"),
        "padSilence": ("--json-errors", "--describe-padding"),
        "removeDcOffset": ("--json-errors", "--describe-dc-removal"),
        "trim": ("--json-errors", "--describe-trim"),
    }
    descriptor = invoke(tool, *options[operation])
    if (descriptor.get("descriptorVersion") != 1 or descriptor.get("operation") != operation
            or descriptor.get("resultVersion") != 1 or descriptor.get("errorVersion") != 1):
        raise ToolError("incompatible_descriptor")
    return descriptor


def invoke_operation(tool, descriptor, *arguments):
    result = invoke(tool, "--json-errors", *arguments)
    if (result.get("resultVersion") != descriptor["resultVersion"]
            or result.get("operation") != descriptor["operation"]):
        raise ToolError("invalid_backend_response")
    return result


def render(tool, descriptor, source, destination, linear_gain):
    return invoke_operation(tool, descriptor, source, destination, linear_gain)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tool", help="Path to the built portable_dsp_wav_gain executable")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("describe")
    render_parser = commands.add_parser("render")
    render_parser.add_argument("source")
    render_parser.add_argument("destination")
    render_parser.add_argument("linear_gain")
    request = parser.parse_args()

    try:
        descriptor = discover(request.tool)
        if request.command == "describe":
            result = descriptor
        else:
            result = render(request.tool, descriptor, request.source, request.destination, request.linear_gain)
    except ToolError as error:
        print(json.dumps({"errorVersion": 1, "code": error.code}), file=sys.stderr)
        return 1
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
