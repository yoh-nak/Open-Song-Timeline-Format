"""Compare typed catalog reads from installed Python and TypeScript SDKs."""
from copy import deepcopy
from itertools import product
import json
from pathlib import Path
import subprocess

from preflight_editing_profile import SdkError
from catalog_reply import read_catalog_reply

HERE = Path(__file__).resolve().parent
FIXTURE = json.loads((HERE.parents[2] / "sdk/fixtures/tool-parameter-catalog.json").read_bytes())


def main():
    cases, results = [], []
    catalog = FIXTURE["catalog"]
    expected = {key: catalog[key] for key in ("instanceId", "plugin", "projectId", "projectRevision")}

    def add(value, error=None, *, wire=None):
        wire = wire if wire is not None else json.dumps(value, ensure_ascii=False)
        cases.append(dict(wire=wire, expected=expected))
        results.append(error or value)

    for row in catalog["parameters"][:3]:
        for flags in product((False, True), repeat=4):
            item = deepcopy(row)
            item["access"] = dict(zip(("read", "write", "automate", "modulate"), flags))
            if not flags[0]:
                del item["value"]
            add(dict(catalog, parameters=[item]))
            # Inverting the grant without changing the value must reject the entire reply.
            bad = deepcopy(item)
            bad["access"]["read"] = not flags[0]
            add(dict(catalog, parameters=[bad]), "SDK.INVALID_STRUCTURE")
    for entry in FIXTURE["cases"]:
        value = deepcopy(catalog)
        parent = value
        for key in entry["path"][:-1]:
            parent = parent[key]
        key = entry["path"][-1]
        if entry.get("remove"):
            del parent[key]
        else:
            parent[key] = entry["set"]
        add(value, entry.get("code", "SDK.INVALID_STRUCTURE"))
    for change in (dict(instanceId="second"), dict(projectId="other"), dict(projectRevision=4),
                   dict(plugin=dict(catalog["plugin"], format="vst3")),
                   dict(plugin=dict(catalog["plugin"], pluginId="different"))):
        add({**catalog, **change}, "wrong-target")
    add(dict(catalog, parameters=[]))
    value = deepcopy(catalog)
    value["parameters"][0]["name"] = "音量 🎵"
    choices = value["parameters"][2]["choices"]
    choices[1]["label"] = choices[0]["label"]
    wire = json.dumps(value, ensure_ascii=False)
    wire += " " * (65536 - len(wire.encode()))
    add(value, wire=wire)
    add(value, "SDK.RESOURCE_LIMIT", wire=wire + " ")
    add(None, "SDK.DUPLICATE_KEY", wire='{"revision":1,"revision":1}')

    node = json.loads(subprocess.check_output(["node", HERE / "catalog-contract.mjs"],
                                              input=json.dumps(cases).encode()))
    for index, (case, wanted, js) in enumerate(zip(cases, results, node, strict=True)):
        try:
            actual = read_catalog_reply(case["wire"].encode(), expected["instanceId"], plugin=expected["plugin"],
                                        project_id=expected["projectId"], revision=expected["projectRevision"])
        except SdkError as exc:
            actual = exc.diagnostic.code
        except RuntimeError as exc:
            if str(exc) != "catalog identity does not match request":
                raise
            actual = "wrong-target"
        if actual != wanted or js != wanted:
            raise AssertionError((index, wanted, actual, js))
    print(f"Parameter Catalog: {len(cases)} paired cases passed")


if __name__ == "__main__":
    main()
