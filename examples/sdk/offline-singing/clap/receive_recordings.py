"""Offline host: bind trusted worker stdout to the exact packets being queued."""
from dataclasses import dataclass
from hashlib import sha256
import struct

from receive_transition import parse, require
from tempo_anchor import tempo_anchor


@dataclass(frozen=True)
class RenderResult:
    receipt: bytes  # direct stdout of the successful worker, never supplied by a score
    packet: bytes


def receive_recordings(source_hash, maps, results):
    """Return immutable full packets in host voice order, or reject the whole set."""
    require(isinstance(maps,dict) and 1<=len(maps)<=16 and isinstance(results,dict)
            and maps.keys()==results.keys(), "missing or unexpected recorded voice")
    packets = {}
    for voice,raw in maps.items():
        require(isinstance(voice,str) and voice and isinstance(raw,bytes)
                and len(raw)<=1048576, "invalid host recording map")
        config = parse(raw)
        require(isinstance(config,dict) and config.get("format") in
                ("recorded-phrase/1","recorded-phrase/2","recorded-phrase/3")
                and config.get("voiceId")==voice and config.get("sourceSha256")==source_hash,
                "recordings map does not match voice or score")
        item = results[voice]
        require(isinstance(item,RenderResult) and isinstance(item.receipt,bytes)
                and len(item.receipt)<=16384 and isinstance(item.packet,bytes),
                "invalid recorded result")
        r = parse(item.receipt)
        packet = item.packet
        require(26<=len(packet)<=24+2*2880000 and packet[:8]==b"OSTFPCM1",
                "invalid recorded packet")
        rate,count,origin = struct.unpack_from("<IIQ",packet,8)
        require(rate==48000 and len(packet)==24+2*count and origin+count<=2147483647*48000,
                "invalid recorded packet geometry")
        expected = dict(format="recorded-render/1",voiceId=voice,sourceSha256=source_hash,
                        recordingsSha256=sha256(raw).hexdigest(),
                        packetSha256=sha256(packet).hexdigest(),rateHz=rate,
                        firstFrame=origin,frames=count)
        require(r==expected and all(type(r[k]) is int for k in ("firstFrame","frames","rateHz")),
                "recorded result mismatch for "+voice)
        packets[voice]=packet
    return packets


def receive_switch(before,after,tick,rate,old_maps,new_maps,old_results,new_results):
    """Validate both sets against host-owned score snapshots and the same routing."""
    require(isinstance(before,bytes) and isinstance(after,bytes)
            and isinstance(old_maps,dict) and isinstance(new_maps,dict)
            and list(old_maps)==list(new_maps), "changed voice order")
    old_pin,new_pin = sha256(before).hexdigest(),sha256(after).hexdigest()
    old = receive_recordings(old_pin,old_maps,old_results)
    new = receive_recordings(new_pin,new_maps,new_results)
    anchor = tempo_anchor(before,after,tick,rate,old_pin,new_pin)
    return anchor,old,new
