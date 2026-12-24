# SPDX-License-Identifier: MIT
"""Conservative direct-call check for the pinned Clang build, not a timing proof."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def inspect(units):
    bodies = {}
    for ir in units:
        for name, body in re.findall(r"^define [^@\n]*@([^(]+)\([^\n]*\{(.*?)^\}", ir, re.M | re.S):
            bodies.setdefault(name, set()).add(body)
    pending = ["peak_process_trim_events", "peak_process_trim_events_lr", "peak_process_pairs", "peak_process_pairs_lr", "peak_replay_pairs", "peak_replay_pairs_lr", "peak_replay", "peak_replay_lr", "peak_prime_trim", "peak_prime_trim_lr", "peak_prime_history", "peak_prime_history_lr", "peak_discard_history", "peak_queue_submit_segment", "peak_queue_plan_segment", "peak_queue_submit_at", "peak_queue_plan_span", "peak_queue_poll", "peak_queue_apply_next", "peak_queue_submit", "peak_apply_settings", "peak_save_settings", "peak_display_begin_segment", "peak_display_publish", "peak_display_take", "peak_enable_output_meter", "peak_read_output_meter", "peak_drain_events", "peak_drain_events_lr", "peak_fill_tail_events", "peak_fill_tail_events_lr", "peak_process_events", "peak_process_events_lr", "peak_ramp_output_limit", "peak_set_output_limit", "peak_clear_output_limit", "peak_set_bypass", "peak_fill_tail", "peak_fill_tail_lr", "peak_process", "peak_process_lr", "peak_set_trim", "peak_drain", "peak_drain_lr", "duck_display_begin_segment", "duck_display_publish", "duck_display_take", "duck_read_meter", "duck_save_settings", "duck_process_interleaved", "duck_process", "duck_set_mix", "ping_set_bypass", "ping_get_settings", "ping_process", "ping_process_planar", "ping_process_planar_packet", "ping_process_packet"]
    visited = set()
    while pending:
        name = pending.pop()
        if name in visited:
            continue
        visited.add(name)
        if name not in bodies:
            raise ValueError(f"Unaudited call {name}")
        for line in "\n".join(bodies[name]).splitlines():
            if re.search(r"\b(call|invoke|callbr)\s", line):
                callee = re.search(r'@([^ (]+)\(', line)
                if not callee:
                    raise ValueError(f"Unresolved call {line}")
                target = callee[1]
                # C runtime math is a leaf of this source audit. It does not
                # inspect the implementation loaded by the OS.
                if target == "llvm.vector.reduce.xor.v4i32":  # CRC reduction
                    continue
                if target in {"exp", "log", "llvm.log.f64", "llvm.exp.f64"}:
                    continue
                if not re.fullmatch(r"llvm\.(?:lifetime\.(?:start|end)|memcpy|memset|memmove|is\.fpclass|"
                                    r"umul\.with\.overflow|uadd\.with\.overflow|umin|umax|smin|smax|fmuladd|fma|fabs|assume|experimental\.noalias\.scope\.decl)"
                                    r"(?:\.[a-z0-9]+)*", target):
                    pending.append(target)
    required = {"portable_dsp_c_sample_peak_limiter_reset", "portable_dsp_c_sample_peak_limiter_process", "portable_dsp_c_compressor_process_sidechain_curve_planar", "portable_dsp_c_gain_smoother_process_planar", "portable_dsp_c_delay_process_planar"}
    if not required <= visited:
        raise ValueError("Missing ABI paths")
    return visited


def main(sdk):
    units = []
    with tempfile.TemporaryDirectory() as tmp:
        for src in [Path(__file__).with_name("ping_insert.c"), Path(__file__).with_name("duck_insert.c"),
                    Path(__file__).with_name("duck_display.c"), Path(__file__).with_name("peak_display.c"), Path(__file__).with_name("peak_insert.c"), Path(__file__).with_name("peak_queue.c"),
                    *(sdk/"src"/name for name in ("c_api.cpp", "gain.cpp", "delay.cpp", "compressor.cpp", "sample_peak_limiter.cpp"))]:
            out = Path(tmp)/"unit.ll"
            cmd = ["clang", "-std=c11" if src.name.endswith(("_display.c","_queue.c")) else "-std=c99"] if src.suffix == ".c" else [
                "clang++", "-std=c++17", "-DPORTABLE_DSP_C_BUILDING_LIBRARY"]
            subprocess.run([*cmd, "-O2", "-S", "-emit-llvm", "-I", sdk/"include", src, "-o", out],
                           check=True)
            units.append(out.read_text(encoding="utf-8"))
    visited = inspect(units)
    for call in ("@malloc(i64 4)", "@WaitForSingleObject(ptr null, i32 1)", "%indirect()"):
        probe = units + ["define void @probe() {\n  call void " + call + "\n}\n"]
        probe[0] = re.sub(r"(^define [^@\n]*@ping_process\([^\n]*\{)", r"\1\n  call void @probe()",
                          probe[0], count=1, flags=re.M)
        try:
            inspect(probe)
        except ValueError:
            continue
        raise ValueError(f"Missed injected call {call}")
    print("Twenty-two processing/drain paths and thirty-six controls direct-call audit passed", len(visited), "definitions, 3 negative controls")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
