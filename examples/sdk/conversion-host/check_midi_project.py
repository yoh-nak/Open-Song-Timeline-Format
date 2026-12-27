"""Create, extract and re-export a score-only performance project."""
import json
from hashlib import sha256
from check_midi_performance import fixture, route, worker


def request(fmt, target):
    req = route(fmt)
    req["target"] = target
    req["options"].update(projectId="take-1", title="演奏", padToBar=True)
    return req


def check():
    for fmt in (0, 1):
        for target, edition in (("ostfp@1.2.0", "ostf@5.2.0"), ("ostfp@2.0.0", worker.CORE)):
            req = request(fmt, target)
            info, project = worker.prepare(req, fixture(fmt))
            assert worker.prepare(req, fixture(fmt))[1] == project
            _, raw = worker.prepare(dict(source=target, target=edition), project)
            assert sha256(raw).hexdigest() == info["report"]["scoreSha256"]
            assert info["report"]["paddedTicks"] == 1890
            score = json.loads(raw)
            assert score["timeline"]["duration"] == 1920
            assert score["timeline"]["sections"][0]["name"] == "演奏"
            assert all(t["clips"][0]["duration"] == 1920 for t in score["tracks"])
            _, midi = worker.prepare(dict(source=target, target="smf@1"), project)
            _, restored = worker.prepare(route(1), midi)
            back = json.loads(restored)
            for before, after in zip(score["tracks"], back["tracks"], strict=True):
                assert before["midi"] == after["midi"] and before["trackType"] == after["trackType"]
                for key in ("notes", "midiEvents"):
                    def events(track):
                        rows = []
                        for event in track["clips"][0].get(key, []):
                            row = {k: v for k, v in event.items() if k not in ("id", "channel")}
                            if key == "notes":
                                row.setdefault("releaseVelocity", 0)
                            rows.append(row)
                        return rows
                    assert events(before) == events(after), (events(before), events(after))
            print(fmt, target, "score digest and performance matched")


if __name__ == "__main__":
    check()
