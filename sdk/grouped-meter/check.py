# SPDX-License-Identifier: MIT
import json
from pathlib import Path
from grouped_meter import group_spans

cases = json.loads(Path(__file__).with_name("cases.json").read_bytes())
for args, expected in cases["valid"]:
    if list(map(list, group_spans(*args))) != expected:
        raise AssertionError(args)
for args in cases["invalid"]:
    try:
        group_spans(*args)
    except ValueError:
        continue
    raise AssertionError(args)
print("Python grouped meter OK")
