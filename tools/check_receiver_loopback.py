"""Exercise independent local deadlines with actual IPv4 loopback datagrams."""
import json
import socket
from time import perf_counter_ns

from device_receiver import Receiver, frame, NS_PER_MS


def poll(sock, peer, receiver):
    """Wait at most until the local deadline, even with unrelated traffic."""
    while receiver.deadline is not None:
        now = perf_counter_ns()
        remaining = receiver.deadline - now
        if remaining <= 0:
            return receiver.receive(now)
        sock.settimeout(remaining / 1_000_000_000)
        try:
            data, source = sock.recvfrom(65535)
        except TimeoutError:
            continue
        except OSError:
            return receiver.halt("socket-error")
        if source == peer:
            return receiver.receive(perf_counter_ns(), data)
    return receiver.result("disarmed")


def check():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock, socket.socket(
            socket.AF_INET, socket.SOCK_DGRAM) as sender:
        sock.bind(("127.0.0.1", 0))
        sender.bind(("127.0.0.1", 0))
        peer = sender.getsockname()
        receiver = Receiver()

        def deliver(data, expected):
            sender.sendto(data, sock.getsockname())
            row = poll(sock, peer, receiver)
            if row["outcome"] != expected:
                raise ValueError(row)
            return row

        receiver.arm(1, perf_counter_ns())
        deliver(frame(1, 1, 60, 90), "note")
        deliver(frame(1, 2, 64, 80), "note")
        # Omit release 3, but keep the heartbeat stream alive.
        gap = deliver(frame(1, 4), "gap")
        receiver.arm(2, perf_counter_ns())
        deliver(frame(1, 3, 60, 0), "wrong-epoch")
        deliver(frame(2, 1, 67, 70), "note")
        deliver(frame(2, 2), "heartbeat")
        due = receiver.deadline
        sender.close()
        timeout = poll(sock, peer, receiver)
        late = (receiver.now - due) / NS_PER_MS
        if (timeout["outcome"] != "timeout" or late < 0
                or [p["midi"] for p in gap["packets"]] != ["803c00", "804000"]
                or [p["midi"] for p in timeout["packets"]] != ["804300"]
                or receiver.active or receiver.deadline is not None):
            raise ValueError((gap, timeout))
        return dict(gap=gap, timeout=timeout, wakeupAfterDeadlineMs=late)


if __name__ == "__main__":
    print(json.dumps(check()))
