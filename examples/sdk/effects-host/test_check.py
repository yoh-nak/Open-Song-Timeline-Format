# SPDX-License-Identifier: MIT
import csv
import io
import math
from statistics import median
import shutil
from pathlib import Path
import tempfile
import unittest

from stages import schedule, summarize_stages
from alternate import captures, compare, write_summary
from check import check_ping_both, check_ping_returns, check_ping_mix, check_ping_redirect, check_ping_automation, check_ping_loop, check_ping_seek, summarize, clock_report, cpu_report, read_trace, validate_trace


class TraceTest(unittest.TestCase):
    def test_ping_time_reverse(self):
        rows = read_trace(Path(__file__).with_name("ping-time-reverse.csv"))
        self.assertEqual(check_ping_both(rows, reverse=True), 50)
        with self.assertRaises(ValueError):
            check_ping_both(rows[:-1], reverse=True)
        for i, key, value in ((3, "long_mix", ".515625"), (3, "left", "0"), (6, "long_mix", ".375"),
                              (15, "long_mix", ".75"), (20, "replayed", "0"), (28, "right", ".5"),
                              (40, "feedback", "0"), (42, "last_right", "nan"), (49, "meter_end", "0")):
            bad = rows.copy()
            bad[i] = dict(rows[i], **{key: value})
            with self.subTest(i=i, key=key), self.assertRaises(ValueError):
                check_ping_both(bad, reverse=True)

    def test_ping_time_seek(self):
        rows = read_trace(Path(__file__).with_name("ping-time-seek.csv"))
        self.assertEqual(check_ping_both(rows, change=True), 44)
        with self.assertRaises(ValueError):
            check_ping_both(rows[:-1], change=True)
        for i, key, value in ((1, "long_mix", "0"), (3, "left", ".375"), (3, "right", "0"),
                              (7, "left", "0"), (11, "feedback", ".5"), (18, "replayed", "0"),
                              (25, "long_mix", "nan"), (32, "last_left", "nan"), (43, "meter_end", "0")):
            bad = rows.copy()
            bad[i] = dict(rows[i], **{key: value})
            with self.subTest(i=i, key=key), self.assertRaises(ValueError):
                check_ping_both(bad, change=True)

    def test_ping_both_seek(self):
        rows = read_trace(Path(__file__).with_name("ping-both-seek.csv"))
        self.assertEqual(check_ping_both(rows, seek=True), 36)
        with self.assertRaises(ValueError):
            check_ping_both(rows[:-1], seek=True)
        for i, key, value in ((1, "wet", ".5"), (5, "left", "0"), (8, "replayed", "0"),
                              (9, "feedback", ".75"), (16, "from", "0"), (17, "frames", "257"),
                              (24, "right", "0"), (28, "last_left", "nan"), (35, "meter_end", "0")):
            bad = rows.copy()
            bad[i] = dict(rows[i], **{key: value})
            with self.subTest(i=i, key=key), self.assertRaises(ValueError):
                check_ping_both(bad, seek=True)

    def test_ping_both(self):
        rows = read_trace(Path(__file__).with_name("ping-both.csv"))
        self.assertEqual(check_ping_both(rows), 72)
        with self.assertRaises(ValueError):
            check_ping_both(rows[:-1])
        for i, key, value in ((1, "wet", ".5"), (4, "feedback", "0"), (7, "right", ".5"),
                              (7, "next_left", "0"), (17, "left", ".5"), (25, "at", "0"),
                              (61, "feedback", ".75"), (71, "next_right", "nan")):
            bad = rows.copy()
            bad[i] = dict(rows[i], **{key: value})
            with self.subTest(i=i, key=key), self.assertRaises(ValueError):
                check_ping_both(bad)

    def test_ping_returns(self):
        rows = read_trace(Path(__file__).with_name("ping-returns.csv"))
        self.assertEqual(check_ping_returns(rows), 36)
        with self.assertRaises(ValueError):
            check_ping_returns(rows[:-1])
        for i, key, value in ((0, "hz", "48000"), (1, "at", "0"), (4, "feedback", ".5"),
                              (4, "right", "0"), (5, "next_left", "0"), (10, "next_right", "nan"),
                              (33, "feedback", "1"), (35, "left", "1")):
            broken = rows.copy()
            broken[i] = dict(rows[i], **{key: value})
            with self.subTest(i=i, key=key), self.assertRaises(ValueError):
                check_ping_returns(broken)

    def test_ping_mix(self):
        rows = read_trace(Path(__file__).with_name("ping-mix.csv"))
        self.assertEqual(check_ping_mix(rows), 38)
        with self.assertRaises(ValueError):
            check_ping_mix(rows[:-1])
        for i, key, value in ((3, "wet", ".5"), (4, "left", "0"), (6, "at", "1"),
                              (8, "right", "0"), (11, "left", ".25"), (31, "right", "-.125"),
                              (37, "wet", "nan")):
            broken = rows.copy()
            broken[i] = dict(rows[i], **{key: value})
            with self.subTest(i=i, key=key), self.assertRaises(ValueError):
                check_ping_mix(broken)

    def test_ping_redirect(self):
        rows = read_trace(Path(__file__).with_name("ping-redirect.csv"))
        self.assertEqual(check_ping_redirect(rows), 252)
        with self.assertRaises(ValueError):
            check_ping_redirect(rows[:-1])
        for i, field, bad in ((1, "dry", ".3125"), (1, "right", ".125"), (4, "dry", ".49"),
                              (21, "offset", "0"), (43, "at", "0"), (251, "left", "0")):
            broken = rows.copy()
            broken[i] = dict(rows[i], **{field: bad})
            with self.subTest(i=i, field=field), self.assertRaises(ValueError):
                check_ping_redirect(broken)

    def test_ping_automation(self):
        rows = read_trace(Path(__file__).with_name("ping-automation.csv"))
        self.assertEqual(check_ping_automation(rows), 420)
        self.assertEqual([float(rows[i]["reset_wet"]) for i in (70, 71)], [.25, 0.])
        with self.assertRaises(ValueError):
            check_ping_automation(rows[:-1])
        for i, field, bad in ((1, "dry", ".5"), (2, "dry", "0"), (4, "dry", ".125"),
                              (70, "reset_wet", "0"), (71, "right", "0"), (72, "right", ".0625"),
                              (110, "side", "0"), (419, "at", "0")):
            broken = rows.copy()
            broken[i] = dict(rows[i], **{field: bad})
            with self.subTest(i=i, field=field), self.assertRaises(ValueError):
                check_ping_automation(broken)

    def test_ping_loop(self):
        rows = read_trace(Path(__file__).with_name("ping-loop.csv"))
        self.assertEqual(check_ping_loop(rows), 128)
        with self.assertRaises(ValueError):
            check_ping_loop(rows[:-1])
        for i, field, bad in ((0, "at", "11025"), (3, "right", "0"), (9, "left", ".25"),
                              (14, "right", ".25"), (32, "side", "0"), (127, "reset_wet", "0")):
            broken = rows.copy()
            broken[i] = dict(rows[i], **{field: bad})
            with self.subTest(i=i, field=field), self.assertRaises(ValueError):
                check_ping_loop(broken)

    def test_ping_seek(self):
        rows = read_trace(Path(__file__).with_name("ping-seek.csv"))
        self.assertEqual(check_ping_seek(rows), 48)
        with self.assertRaises(ValueError):
            check_ping_seek(rows[:-1])
        for i, field, bad in ((1, "right", "0"), (1, "left", ".5"), (2, "target", "49612"),
                              (6, "left", ".125"), (9, "replayed", "0"), (10, "meter_end", "0"),
                              (11, "frames", "256"), (47, "right", "nan")):
            broken = rows.copy()
            broken[i] = dict(rows[i], **{field: bad})
            with self.subTest(i=i, field=field), self.assertRaises(ValueError):
                check_ping_seek(broken)

    def test_ping_tail(self):
        rows = read_trace(Path(__file__).with_name("ping-tail.csv"))
        self.assertEqual(len(rows), 36)
        signals = ("silence", "cut", "tail")
        for i, r in enumerate(rows):
            hz = (44100, 48000)[i//18]
            trial = i%18//3+1
            self.assertEqual(int(r["hz"]), hz)
            self.assertEqual(int(r["trial"]), trial)
            self.assertEqual(r["signal"], signals[(trial+i%3)%3])
            self.assertEqual(int(r["lag"]), (hz+4)//8)
            self.assertEqual(int(r["frames"]), 4*hz)
            peak = float(r["last_peak"])
            if r["signal"] == "tail":
                self.assertTrue(0 < peak < 1e-8)
            else:
                self.assertEqual(peak, 0)
            self.assertTrue(0 < float(r["elapsed_us"]) < math.inf)
            self.assertTrue(0 < int(r["cycles"]) < 2**64)
        for hz, expected in (("44100", [39385635, 42261969, 40243510]),
                             ("48000", [43987248, 44076825, 43537471])):
            self.assertEqual([median(int(r["cycles"]) for r in rows
                                     if r["hz"] == hz and r["signal"] == signal)
                              for signal in signals], expected)

    def test_meter_cost(self):
        folder = Path(__file__).parent
        for name, push, live in (("cpu", 326632743, 8794096),
                                 ("cpu-buffered", 325906435, 9023476),
                                 ("44100", 299892496, 9069685)):
            trace = "fixed44100" if name == "44100" else folder/(name+".csv")
            spec = schedule(trace)
            rows = read_trace(folder/(name+"-meter.csv"))
            result = summarize_stages(rows, *spec, meter=True)
            self.assertEqual((result["push"][1], result["read_live"][1]), (push, live))
            for broken in (rows[:-1], rows[::-1], [dict(rows[0], blocks="1"), *rows[1:]],
                           [rows[0], dict(rows[1], blocks="0"), *rows[2:]]):
                with self.assertRaises(ValueError):
                    summarize_stages(broken, *spec, meter=True)
            with self.assertRaises(ValueError):
                summarize_stages(rows, *spec)

    def test_stage_replay(self):
        folder = Path(__file__).parent
        for name, expected in (("cpu", 336582024), ("cpu-buffered", 340236928)):
            spec = schedule(folder/(name+".csv"))
            rows = read_trace(folder/(name+"-stages.csv"))
            result = summarize_stages(rows, *spec)
            self.assertEqual(result["meter"][1], expected)
            with self.assertRaises(ValueError):
                summarize_stages(rows[:-1], *spec)
            for key, value in (("trial", "0"), ("stage", "gain"), ("packets", "1"),
                               ("blocks", "1"), ("hz", "44100"), ("frames", "1"),
                               ("elapsed_us", "nan"), ("cycles", "0")):
                with self.subTest(key=key), self.assertRaises(ValueError):
                    summarize_stages([dict(rows[0], **{key: value}), *rows[1:]], *spec)
        with self.assertRaises(ValueError):
            summarize_stages(rows, *schedule(folder/"cpu.csv"))

    def test_cpu_traces(self):
        for name, count, late, peak, typical in (
                ("cpu.csv", 2973, 0, 595066, 156006),
                ("cpu-buffered.csv", 2959, 2, 616546, 139111)):
            path = Path(__file__).with_name(name)
            rows = read_trace(path)
            log = []
            result = validate_trace(path, rows, continuous=True, profile=True, report=log.append)
            self.assertEqual(result["dsp_over_packet"], late)
            self.assertEqual(sum(line.startswith("overrun at ") for line in log), late)
            cpu = cpu_report(rows, 48000, log.append)
            self.assertEqual((cpu["step"], cpu["zero"]), (156250, count-3))
            self.assertEqual((cpu["peak_ticks"], cpu["peak_cycles"], cpu["median_cycles"]),
                             (0, peak, typical))
            with self.assertRaises(ValueError):
                summarize(path, continuous=True)
        with self.assertRaises(ValueError):
            validate_trace(path, read_trace(path.with_name("continuous.csv")), continuous=True, profile=True)

    def test_cpu_counters(self):
        rows = read_trace(Path(__file__).with_name("cpu.csv"))[:2]
        for key, bad in (("cpu_begin_100ns", "0"), ("cpu_end_100ns", "0"),
                         ("cycles_begin", "0"), ("cycles_end", "0"),
                         ("cycles_end", str(2**64)), ("cycles_end", ""), ("cpu_end_100ns", "-1")):
            with self.subTest(key=key, bad=bad), self.assertRaises(ValueError):
                cpu_report([rows[0], dict(rows[1], **{key: bad})], 48000)
        with self.assertRaises(ValueError):
            cpu_report([dict(rows[0], cycles_end=rows[0]["cycles_begin"])], 48000)
        del rows[1]["cycles_end"]
        with self.assertRaises(ValueError):
            cpu_report(rows, 48000)

    def test_alternating_summary(self):
        folder = Path(__file__).with_name("alternating")
        runs = compare(folder)
        self.assertEqual([r["capacity_frames"] for r in runs], [1440, 2880]*3)
        out = io.StringIO()
        write_summary(runs, out)
        self.assertEqual(out.getvalue(), (folder/"summary.csv").read_text())

    def test_alternating_evidence(self):
        folder = Path(__file__).with_name("alternating")
        with tempfile.TemporaryDirectory() as tmp:
            targets = [p for _, p in captures(Path(tmp))]
            def copy(source, dest):
                shutil.copyfile(folder/targets[source].name, targets[dest])
            copy(1, 0)
            with self.assertRaisesRegex(ValueError, "capacity"):
                compare(Path(tmp))
            copy(0, 0)
            with self.assertRaises(FileNotFoundError):
                compare(Path(tmp))
            copy(1, 1)
            copy(0, 2)
            with self.assertRaisesRegex(ValueError, "out-of-order"):
                compare(Path(tmp))

    def test_continuous(self):
        for name, capacity, empty in (("continuous.csv", 1440, 2), ("buffered.csv", 2880, 0)):
            path = Path(__file__).with_name(name)
            self.assertEqual(summarize(path, continuous=True), empty)
            with path.open() as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(int(rows[0]["capacity"]), capacity)
            self.assertEqual(sum(int(r["frames"]) for r in rows), 1440000)
            with self.assertRaises(ValueError):
                summarize(path, feedback=True)

    def test_phase_errors(self):
        with Path(__file__).with_name("continuous.csv").open() as f:
            rows = list(csv.DictReader(f))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"bad.csv"
            for key, value in (("wait_us", "inf"), ("wait_us", "900000"),
                               ("release_us", "-1"), ("acquire_us", "123456"),
                               ("forced", "1"), ("skipped", "1"), ("feedback_permille", "0")):
                with self.subTest(key=key):
                    with path.open("w", newline="") as f:
                        writer = csv.DictWriter(f, fieldnames=rows[0])
                        writer.writeheader()
                        writer.writerow(dict(rows[0], **{key: value}))
                        writer.writerows(rows[1:])
                    with self.assertRaises(ValueError):
                        summarize(path, continuous=True)

    def test_feedback_block(self):
        path = Path(__file__).with_name("feedback-block.csv")
        self.assertEqual(summarize(path, feedback=True), 4)
        def recovery(trace):
            with trace.open() as f:
                return [(r["start"], r["skipped"], r["resume_wet_peak"])
                        for r in csv.DictReader(f) if r["forced"] == "1"]
        # These two captures have the same source targets, despite different
        # packet boundaries and an additional empty queue in the batch run.
        self.assertEqual(recovery(path), recovery(path.with_name("feedback.csv")))
        with path.open() as f:
            extra = [int(r["start"]) for r in csv.DictReader(f)
                     if not int(r["forced"]) and not int(r["queued"])]
        self.assertEqual(extra, [156240])

    def test_feedback(self):
        path = Path(__file__).with_name("feedback.csv")
        self.assertGreaterEqual(summarize(path, feedback=True), 3)
        with self.assertRaises(ValueError):
            summarize(path, advance=True)
        with path.open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(sum(int(r["skipped"]) for r in rows), 16800)
        self.assertEqual(sum(int(r["frames"]) for r in rows), 223200)
        last = max(i for i, r in enumerate(rows) if int(r["forced"]))
        with tempfile.TemporaryDirectory() as folder:
            trace = Path(folder)/"bad.csv"
            for key, value in (("feedback_permille", "0"), ("resume_wet_peak", ".25"),
                               ("resume_wet_peak", "0"), ("skipped", "6000")):
                with self.subTest(key=key, value=value):
                    broken = rows.copy()
                    broken[last] = dict(rows[last], **{key: value})
                    with trace.open("w", newline="") as f:
                        writer = csv.DictWriter(f, fieldnames=rows[0])
                        writer.writeheader()
                        writer.writerows(broken)
                    with self.assertRaises(ValueError):
                        summarize(trace, feedback=True)

    def test_recordings(self):
        self.assertEqual(summarize(Path(__file__).with_name("normal.csv")), 1)
        self.assertEqual(summarize(Path(__file__).with_name("delayed.csv"), True), 1)

    def test_clocks(self):
        self.assertEqual(summarize(Path(__file__).with_name("clock-normal.csv")), 0)
        path = Path(__file__).with_name("clock-delayed.csv")
        self.assertEqual(summarize(path, True), 1)
        with path.open() as stream:
            rows = list(csv.DictReader(stream))
        freq, _, windows = clock_report(rows, 48000)
        self.assertEqual(freq, 384000)
        start, immediate, later = windows[0]
        self.assertEqual(start, 48000)
        self.assertEqual(immediate, (138.2144, 2337, 4297.2912))
        self.assertTrue(4700 < later[2] < 4900)
        pivot = next(i for i, r in enumerate(rows) if r["forced"] == "1")
        self.assertIsNone(clock_report(rows[:pivot+2], 48000)[2][0][2])
        for key, bad in (("clock_hz", "0"), ("clock_hz", "48000"), ("position", "-1"),
                         ("position", "0"), ("qpc_100ns", "1"), ("position", str(2**64)),
                         ("qpc_100ns", "")):
            with self.subTest(key=key, bad=bad):
                broken = [r.copy() for r in rows]
                broken[pivot][key] = bad
                with self.assertRaises(ValueError):
                    clock_report(broken, 48000)
        del rows[0]["position"]
        with self.assertRaises(ValueError):
            clock_report(rows, 48000)

    def test_clock_units(self):
        # Synthetic 44.1 kHz input with a non-frame clock and a large origin.
        base = 2**60
        rows = [dict(clock_hz="1000000", position=str(base+i*10000),
                     qpc_100ns=str(base+i*100000), queued="1", start=str(i*441))
                for i in range(3)]
        self.assertEqual(clock_report(rows,44100)[1], (20,882,0))
        rows[-1]["position"] = rows[0]["position"]
        rows[1]["position"] = rows[0]["position"]
        with self.assertRaises(ValueError):
            clock_report(rows,44100)

    def test_echo(self):
        path = Path(__file__).with_name("repeat.csv")
        self.assertEqual(summarize(path, repeat=True), 3)
        with path.open() as stream:
            rows = list(csv.DictReader(stream))
        forced = [r for r in rows if r["forced"] == "1"]
        self.assertEqual([int(r["start"]) for r in forced], [48000, 96000, 192000])
        for row, expected in zip(forced, (.25, .0625, .0625)):
            self.assertAlmostEqual(float(row["resume_wet_peak"]), expected, delta=3e-8)
        self.assertTrue(all(w[2] is not None for w in clock_report(rows,48000)[2]))
        with self.assertRaises(ValueError):
            summarize(path, True)
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.csv"
            for key, value in (("echo_frames","5999"), ("resume_wet_peak","0"),
                               ("resume_wet_peak","nan"), ("resume_wet_peak",".25"),
                               ("forced","0"), ("gap_us","100")):
                with self.subTest(key=key, value=value):
                    broken = [r.copy() for r in rows]
                    next(r for r in broken if r["start"]=="96000")[key] = value
                    with bad.open("w", newline="") as stream:
                        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
                        writer.writeheader()
                        writer.writerows(broken)
                    with self.assertRaises(ValueError):
                        summarize(bad, repeat=True)

    def test_advance(self):
        path = Path(__file__).with_name("advance.csv")
        self.assertGreaterEqual(summarize(path, advance=True), 3)
        with path.open() as stream:
            rows = list(csv.DictReader(stream))
        with self.assertRaises(ValueError):
            summarize(path, repeat=True)
        with self.assertRaises(ValueError):
            summarize(path.with_name("repeat.csv"), advance=True)
        self.assertEqual(sum(int(r["frames"]) for r in rows), 223200)
        self.assertEqual([(int(r["start"])-int(r["skipped"]), int(r["start"]))
                          for r in rows if int(r["forced"])],
                         [(48000,50400), (96000,102000), (192240,200640)])
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.csv"
            for index, key, value in ((0,"skipped","1"), (1,"start","102001"),
                                      (1,"skipped","5999"), (1,"catchup_parts","39"),
                                      (1,"catchup_us","nan"), (1,"catchup_us","9999999"),
                                      (2,"resume_wet_peak",".0625"), (2,"forced","0")):
                with self.subTest(index=index, key=key):
                    broken = [r.copy() for r in rows]
                    target = broken[0] if index == 0 else [r for r in broken if r["forced"]=="1"][index]
                    target[key] = value
                    with bad.open("w", newline="") as stream:
                        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
                        writer.writeheader()
                        writer.writerows(broken)
                    with self.assertRaises(ValueError):
                        summarize(bad, advance=True)

    def test_faults(self):
        with Path(__file__).with_name("delayed.csv").open() as stream:
            source = list(csv.DictReader(stream))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            for key, value in (("forced", "0"), ("gap_us", "1"), ("service_us", "nan"),
                               ("start", "0"), ("parts", "1"), ("frames", "2"), ("queued", "1")):
                with self.subTest(key=key):
                    rows = [r.copy() for r in source]
                    next(r for r in rows if r["forced"] == "1")[key] = value
                    with path.open("w", newline="") as stream:
                        writer = csv.DictWriter(stream, fieldnames=list(source[0]))
                        writer.writeheader()
                        writer.writerows(rows)
                    with self.assertRaises(ValueError):
                        summarize(path, True)


if __name__ == "__main__":
    unittest.main()
