"""Replay a simulated stop into a private IPv4 loopback receiver."""
import json
import socket
import struct

from external_session import PROTOCOL, Session


def check():
    steps = [{"atMs": 0, "action": action} for action in ("connect", "inspect", "arm")]
    steps += [
        {"atMs": 10, "action": "on", "pitch": 60, "velocity": 90, "epoch": 1, "seq": 1},
        {"atMs": 20, "action": "on", "pitch": 64, "velocity": 80, "epoch": 1, "seq": 2},
        {"atMs": 30, "action": "disconnect"},
    ]
    request = {"protocol": PROTOCOL, "op": "device.rehearse", "args": {"steps": steps}}
    journal = Session().handle(json.dumps(request).encode())["journal"]
    received = []
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as receiver, socket.socket(
            socket.AF_INET, socket.SOCK_DGRAM) as sender:
        receiver.bind(("127.0.0.1", 0))
        sender.bind(("127.0.0.1", 0))
        receiver.settimeout(2)
        for row in journal:
            for packet in row["packets"]:
                sender.sendto(bytes.fromhex(packet["osc"]), receiver.getsockname())
                data, peer = receiver.recvfrom(1024)
                if peer != sender.getsockname() or data[:12] != b"/note\0\0\0,ii\0":
                    raise ValueError("unexpected sender or OSC header")
                received.append(struct.unpack(">ii", data[12:]))
    if received != [(60, 90), (64, 80), (60, 0), (64, 0)]:
        raise ValueError(received)
    print(json.dumps(received))


if __name__ == "__main__":
    check()
