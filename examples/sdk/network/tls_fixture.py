"""Ephemeral test-only identities. Never install this CA in a system trust store."""
from datetime import datetime, timedelta, timezone
from ipaddress import ip_address
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID


def identities(folder, prefix="", *, address="127.0.0.1"):
    folder = Path(folder)
    now = datetime.now(timezone.utc)
    issuer = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, prefix + "OSTF test CA")])
    authority = ec.generate_private_key(ec.SECP256R1())

    def issue(name, key, ca=False, server=False):
        builder = (x509.CertificateBuilder()
                   .subject_name(name).issuer_name(issuer).public_key(key.public_key())
                   .serial_number(x509.random_serial_number())
                   .not_valid_before(now - timedelta(minutes=1))
                   .not_valid_after(now + timedelta(hours=1))
                   .add_extension(x509.BasicConstraints(ca=ca, path_length=0 if ca else None), critical=True)
                   .add_extension(x509.SubjectKeyIdentifier.from_public_key(key.public_key()), critical=False)
                   .add_extension(x509.AuthorityKeyIdentifier.from_issuer_public_key(authority.public_key()),
                                  critical=False)
                   .add_extension(x509.KeyUsage(digital_signature=True, content_commitment=False,
                                                key_encipherment=False, data_encipherment=False,
                                                key_agreement=False, key_cert_sign=ca, crl_sign=ca,
                                                encipher_only=False, decipher_only=False), critical=True))
        if not ca:
            usage = ExtendedKeyUsageOID.SERVER_AUTH if server else ExtendedKeyUsageOID.CLIENT_AUTH
            builder = builder.add_extension(x509.ExtendedKeyUsage([usage]), critical=False)
        if server:
            names = x509.SubjectAlternativeName([x509.IPAddress(ip_address(address))])
            builder = builder.add_extension(names, critical=False)
        return builder.sign(authority, hashes.SHA256())

    def save(filename, data):
        path = folder / (prefix + filename)
        with path.open("xb") as stream:
            stream.write(data)
        return str(path)

    pem = serialization.Encoding.PEM
    ca = save("ca.pem", issue(issuer, authority, ca=True).public_bytes(pem))
    files, pins = {}, {}
    for actor in ("server", "alice", "bob", "replacement"):
        key = ec.generate_private_key(ec.SECP256R1())
        name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, actor)])
        cert = issue(name, key, server=actor == "server")
        private = key.private_bytes(pem, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
        files[actor] = dict(ca=ca, cert=save(actor + ".pem", cert.public_bytes(pem)),
                            key=save(actor + ".key", private))
        pins[actor] = cert.fingerprint(hashes.SHA256()).hex()
    return files, pins
