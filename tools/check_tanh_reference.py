"""Recompute the static tanh PCM fixture independently of either SDK or platform tanh."""
from decimal import Decimal, localcontext
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "sdk/fixtures/serial-tanh.json"
LIMITS = {"-0": -0.0, "min-normal": sys.float_info.min, "-min-normal": -sys.float_info.min,
          "max-finite": sys.float_info.max, "-max-finite": -sys.float_info.max, "infinity": math.inf}


def normalize(value):
    if not math.isfinite(value):
        raise ArithmeticError("Nonfinite primitive result")
    return 0.0 if abs(value) < sys.float_info.min else value


def reference_tanh(value):
    # For these ranges the correctly rounded binary64 is x or sign(x), respectively.
    if abs(value) < 2.0**-30:
        return value
    if abs(value) >= 20:
        return math.copysign(1.0, value)
    return float(decimal_tanh(value))


def decimal_tanh(value):
    """Evaluate on a bounded interval for the PCM sweep, retaining 100-digit precision."""
    with localcontext() as context:
        context.prec = 100
        exp = (2 * Decimal.from_float(abs(value))).exp()
        result = (exp - 1) / (exp + 1)
        return -result if value < 0 else result



def evaluate(case, defaults):
    node = {**defaults, **case.get("set", {})}
    width = case.get("channels", 2)
    assert len(case["input"]) % width == 0
    output = []
    for index, raw in enumerate(case["input"]):
        x = LIMITS[raw] if isinstance(raw, str) else float(raw)
        node_id = None
        try:
            if not math.isfinite(x):
                raise ArithmeticError("Nonfinite input")
            node_id = node["id"]
            z = normalize(x * node["drive"])
            angle = normalize(z / node["ceiling"])
            wet = normalize(node["ceiling"] * normalize(reference_tanh(angle)))
            dry_part = normalize(normalize(1 - node["mix"]) * x)
            output.append(normalize(dry_part + normalize(node["mix"] * wet)))
        except ArithmeticError:
            frame, channel = divmod(index, width)
            return output[:frame * width], {"frame": frame, "channel": channel, "nodeId": node_id}
    return output, None


def main():
    fixture = json.loads(FIXTURE.read_bytes())
    graph = json.loads((ROOT / "examples/sdk/serial-tanh.dsp.json").read_bytes())["graphs"][0]
    for case in fixture["cases"]:
        output, failure = evaluate(case, graph["nodes"][0])
        if sys.argv[1:] == ["--write"]:
            case["output"], case["failure"] = output, failure
        else:
            assert not sys.argv[1:]
            assert (output, failure) == (case["output"], case["failure"]), case["name"]
    if sys.argv[1:]:
        FIXTURE.write_bytes((json.dumps(fixture, indent=2) + chr(10)).encode())
    print(f"{len(fixture['cases'])} independent tanh PCM expectations checked.")


if __name__ == "__main__":
    main()
