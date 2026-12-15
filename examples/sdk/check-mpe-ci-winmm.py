# SPDX-License-Identifier: MIT
"""Connect the scoped MPE Discovery example to explicitly selected WinMM ports."""

import argparse
from contextlib import contextmanager
from importlib import import_module
import json
from math import ceil
from pathlib import Path
from queue import Empty, Queue
import secrets
import subprocess
from threading import Thread


session = import_module("check-mpe-ci-session")
ci = session.ci


def list_ports(probe):
    result = subprocess.run([str(probe), "--list"], capture_output=True, check=True, timeout=5, encoding="utf-8")
    ports = []
    for row in result.stdout.splitlines():
        direction, index, name = row.split("\t", maxsplit=2)
        ports.append({"direction": direction, "index": int(index), "name": name})
    return ports


def select_port(ports, direction, name):
    matches = [port for port in ports if port["direction"] == direction and port["name"] == name]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one {direction} port named {name!r}.")
    return matches[0]


@contextmanager
def probe_commands(command):
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as native:
        responses = Queue(maxsize=4)
        reader = Thread(target=lambda: read_responses(native.stdout, responses), daemon=True)
        reader.start()

        def read():
            try:
                result = responses.get(timeout=5)
            except Empty as error:
                raise ValueError("The WinMM probe did not respond before its deadline.") from error
            if not result or not result.endswith(b"\n"):
                raise ValueError("The WinMM probe closed or returned an incomplete record.")
            return result.strip()

        def exchange(request):
            native.stdin.write(request + b"\n")
            native.stdin.flush()
            return read()

        try:
            if read() != b"ready":
                raise ValueError("The WinMM probe did not confirm port setup.")
            yield exchange
        finally:
            native.stdin.close()
            try:
                native.wait(timeout=3)
            except subprocess.TimeoutExpired:
                native.kill()
                native.wait()
            reader.join(timeout=1)
        if native.returncode:
            raise ValueError(f"The WinMM probe failed with status {native.returncode}.")


def read_responses(stream, responses):
    while True:
        line = stream.readline(2 * ci.MAX_PACKET + 2)
        responses.put(line)
        if not line or not line.endswith(b"\n"):
            return


def send_sysex(exchange, packet):
    if not ci.valid_sysex(packet) or packet[1] != 0x7e or packet[3] != 0x0d:
        raise ValueError("Expected a bounded MIDI-CI SysEx packet.")
    if exchange(b"send " + packet.hex().encode("ascii")) != b"sent":
        raise ValueError("The WinMM probe did not confirm SysEx output.")


def receive_sysex(exchange, timeout=2):
    if not 0 <= timeout <= 3.5:
        raise ValueError("Expected a bounded WinMM receive timeout.")
    reply = exchange(f"read {ceil(timeout * 1000)}".encode("ascii"))
    if reply == b"timeout":
        return None
    payload = bytes.fromhex(reply.decode("ascii"))
    if not ci.valid_sysex(payload):
        raise ValueError("The WinMM probe returned an invalid SysEx packet.")
    return payload


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--list", action="store_true")
    mode.add_argument("--dry-run", action="store_true", help="Resolve the selected names without opening them")
    mode.add_argument("--discover", action="store_true", help="Send MIDI-CI Discovery only")
    mode.add_argument("--enable-profile", action="store_true", help="Discover and request the scoped MPE profile")
    parser.add_argument("--input", help="Exact input name from --list")
    parser.add_argument("--output", help="Exact output name from --list")
    args = parser.parse_args()
    if not args.list and (not args.input or not args.output):
        parser.error("Explicit --input and --output names are required.")
    try:
        probe = args.probe.resolve(strict=True)
        ports = list_ports(probe)
        if args.list:
            result = {"ports": ports}
        else:
            selected = [select_port(ports, direction, name)
                        for direction, name in (("in", args.input), ("out", args.output))]
            result = {"status": "selected", "ports": selected}
            if not args.dry_run:
                command = [str(probe), "--ci-session", *(str(port["index"]) for port in selected),
                           *(port["name"].encode("utf-8").hex() for port in selected)]
                with probe_commands(command) as exchange:
                    initiator = secrets.randbelow(session.MUID_LIMIT)

                    def send(packet):
                        send_sysex(exchange, packet)

                    def receive(timeout=2):
                        return receive_sysex(exchange, timeout)

                    if args.enable_profile:
                        responder, discovery, route, transcript = session.establish_route(send, receive, initiator)
                        result.update({"status": "enabled", "route": route, "profileExchange": transcript})
                    else:
                        responder, discovery = session.discover(send, receive, initiator)
                        result["status"] = "discovered"
                    result.update({"initiatorMuid": initiator, "responderMuid": responder, "discovery": discovery})
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        diagnostic = getattr(error, "diagnostic", {"code": "REFERENCE.WINMM_CI_FAILED", "reason": str(error)})
        print(json.dumps({"status": "refused", "diagnostic": diagnostic}))
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
