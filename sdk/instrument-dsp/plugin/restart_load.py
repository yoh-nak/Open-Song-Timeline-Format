"""Repeat the silent Windows restart comparison with two offline CLAP consumers."""
import argparse
import csv
import json
import multiprocessing as mp
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

import recall
import wasapi


def worker(stop, ready, report):
    def run(api, plugin):
        state = recall.at(api.extension(plugin, b"clap.state"), recall.State)
        score = [tuple(map(int, line.split())) for line in Path("recall.events").read_text().splitlines()]
        ref = Path("recall.f32").read_bytes()
        if len(score) != 32 or len(ref) != 65536 or not any(ref):
            raise ValueError("invalid background fixture")
        if recall.restore(state, plugin, Path("setup.bin").read_bytes()) != "ok":
            raise RuntimeError("background restore failed")
        if not api.activate(plugin, 48000, 1, 128):
            raise RuntimeError("background activation failed")
        try:
            if not api.start(plugin):
                raise RuntimeError("background start failed")
            try:
                count = 0
                start, cpu = time.perf_counter(), time.process_time()
                while not stop.is_set():
                    api.reset(plugin)
                    if recall.render(api, plugin, score) != ref:
                        raise ValueError("background PCM mismatch")
                    count += 1
                    if count == 1:
                        ready.set()
                    if time.perf_counter() - start > 150:
                        raise TimeoutError("background render limit")
                report[:] = count, time.perf_counter() - start, time.process_time() - cpu
            finally:
                api.stop(plugin)
        finally:
            api.deactivate(plugin)
    recall.main(run)


def trial(directory, mode):
    directory.mkdir()
    for name in ("clap_host.exe", "setup.bin", "OSTFSynth.clap"):
        shutil.copyfile(name, directory / name)
    ctx = mp.get_context("spawn")
    stop = ctx.Event()
    workers = []
    try:
        for _ in range(2):
            ready, report = ctx.Event(), ctx.Array("d", 3)
            proc = ctx.Process(target=worker, args=(stop, ready, report))
            proc.start()
            workers.append((proc, report))
            if not ready.wait(10):
                raise RuntimeError("background consumer did not become ready")
        start = time.perf_counter()
        subprocess.run([str(directory / "clap_host.exe"), "--wasapi-restart-" + mode],
                       cwd=directory, timeout=120, check=True)
        elapsed = time.perf_counter() - start
    finally:
        stop.set()
        for proc, _ in workers:
            proc.join(10)
            if proc.is_alive():
                proc.terminate()
                proc.join()
    if any(proc.exitcode or report[0] < 2 or report[1] < elapsed or report[2] <= 0
           for proc, report in workers):
        raise RuntimeError("incomplete background load")
    check = Path(__file__).with_name("restart_check.py").resolve()
    subprocess.run([sys.executable, str(check), "--" + mode], cwd=directory, check=True)
    with (directory / f"wasapi-restart-{mode}.csv").open(newline="", encoding="ascii") as source:
        rows = list(csv.DictReader(source))
    if any(row["frames"] != "480" for row in rows):
        raise ValueError("unexpected packet size for 480-frame comparison")
    transitions = rows[32::32]
    result = dict(mode=mode, host_seconds=elapsed, workers=[
        dict(renders=int(r[0]), seconds=r[1], cpu_seconds=r[2]) for _, r in workers])
    for key, samples in (("restart_us", transitions), ("process_us", rows), ("submit_us", rows)):
        result[key] = dict(median_p99_max=wasapi.summarize(samples, key),
                           over_10ms=sum(float(x[key]) > 10000 for x in samples))
    print(json.dumps(result), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new directory for this pair of trials")
    parser.add_argument("--loop-first", action="store_true")
    args = parser.parse_args()
    output = args.output.resolve()
    output.mkdir()
    modes = ("loop", "retained") if args.loop_first else ("retained", "loop")
    results = [trial(output / mode, mode) for mode in modes]
    if (output / "loop/transitions.bin").read_bytes() != (output / "retained/transitions.bin").read_bytes():
        raise ValueError("route histories differ between runs")
    summary = dict(logical_processors=os.cpu_count(), trials=results)
    (output / "comparison.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="ascii")
    print("identical route histories", output.name)


if __name__ == "__main__":
    main()
