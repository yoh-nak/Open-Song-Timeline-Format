"""Loopback mTLS with a private CA and an explicit participant allowlist."""
from hashlib import sha256
from http.server import HTTPServer
import re
import ssl


def server_context(config, approvals):
    pins = config["participants"]
    if (set(pins) != set(approvals) or len(set(pins.values())) != len(pins)
            or any(not re.fullmatch("[0-9a-f]{64}", value) for value in pins.values())):
        raise ValueError("Require one distinct certificate per approved participant")
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_3
    context.verify_mode = ssl.CERT_REQUIRED
    context.load_verify_locations(cafile=config["ca"])
    context.load_cert_chain(config["cert"], config["key"])
    context.num_tickets = 0
    return context


def client_context(config):
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.minimum_version = ssl.TLSVersion.TLSv1_3
    context.load_verify_locations(cafile=config["ca"])
    context.load_cert_chain(config["cert"], config["key"])
    return context


class ReviewServer(HTTPServer):
    def __init__(self, handler, context, pins):
        self.tls = context
        self.pins = pins
        super().__init__(("127.0.0.1", 0), handler)

    def get_request(self):
        sock, address = super().get_request()
        if self.tls is None:
            return sock, address
        try:
            sock.settimeout(4)
            return self.tls.wrap_socket(sock, server_side=True), address
        except OSError:
            sock.close()
            raise

    def allows(self, connection, actor):
        if self.tls is None:
            return True
        peer = connection.getpeercert(binary_form=True)
        return bool(peer) and sha256(peer).hexdigest() == self.pins[actor]
