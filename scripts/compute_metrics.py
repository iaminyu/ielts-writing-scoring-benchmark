"""Recompute every published metric from data/scores.csv (Python 3 standard library only).

Usage: python3 scripts/compute_metrics.py [dataset_root]
Writes results/metrics.json and results/metrics.md.

Two sets of figures are computed:
- August 2026: every platform's score collected by 30 August 2026 (the original columns).
- December 2026: IELTS Writing Practice and IELTSWritingChecker.org as the mean of three runs each, ChatGPT's
  December score, and the August scores of Engnovate and Writing9.
"""
import csv, itertools, json, pathlib, random, sys
from decimal import ROUND_HALF_UP, Decimal

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[1]
PLATFORMS = {
    "ielts_writing_practice": "IELTS Writing Practice",
    "ieltswritingchecker_org": "IELTSWritingChecker.org",
    "chatgpt": "ChatGPT",
    "engnovate": "Engnovate",
    "writing9": "Writing9",
}
# Columns behind each platform's figures. A platform with several columns is scored as the mean of the
# per-column figures; its per-response error in the paired comparisons is the mean of its absolute errors.
AUGUST = {key: [key] for key in PLATFORMS}
DECEMBER = {
    "ielts_writing_practice": ["ielts_writing_practice_2026_12_run1", "ielts_writing_practice_2026_12_run2",
                               "ielts_writing_practice_2026_12_run3"],
    "ieltswritingchecker_org": ["ieltswritingchecker_org_2026_12_run1", "ieltswritingchecker_org_2026_12_run2",
                                "ieltswritingchecker_org_2026_12_run3"],
    "chatgpt": ["chatgpt_2026_12"],
    "engnovate": ["engnovate"],
    "writing9": ["writing9"],
}
BOOTSTRAP_ITERATIONS = 10_000
BOOTSTRAP_SEED = 20260830

rows = list(csv.DictReader(open(ROOT / "data/scores.csv", encoding="utf-8")))
assert len(rows) == 97, f"expected 97 responses, found {len(rows)}"


def summarise_column(subset, column):
    errors = [float(r[column]) - float(r["official_band"]) for r in subset]
    n = len(errors)
    return {
        "n": n,
        "mae": sum(abs(e) for e in errors) / n,
        "bias": sum(errors) / n,
        "exact": sum(e == 0 for e in errors),
        "within_0_5": sum(abs(e) <= 0.5 for e in errors),
        "within_1_0": sum(abs(e) <= 1.0 for e in errors),
        "more_than_1_0": sum(abs(e) > 1.0 for e in errors),
    }


def summarise(subset, columns):
    parts = [summarise_column(subset, c) for c in columns]
    if len(parts) == 1:
        return parts[0]
    mean = {k: sum(p[k] for p in parts) / len(parts) for k in parts[0]}
    mean["n"] = parts[0]["n"]
    return mean


SUBSETS = {
    "all": rows,
    "task_1": [r for r in rows if r["task"] == "Task 1"],
    "task_2": [r for r in rows if r["task"] == "Task 2"],
    "academic": [r for r in rows if r["module"] == "Academic"],
    "general_training": [r for r in rows if r["module"] == "General Training"],
    "recent_cambridge_20_21": [r for r in rows if r["recent_cambridge_20_21"] == "yes"],
}
sources = sorted({r["source"] for r in rows})

# Paired bootstrap of the MAE difference for every pair of platforms (same responses resampled for both).
rng = random.Random(BOOTSTRAP_SEED)
draws = [[rng.randrange(len(rows)) for _ in rows] for _ in range(BOOTSTRAP_ITERATIONS)]


def snapshot(columns_by_platform):
    out = {"platforms": {}, "paired_mae_differences": []}
    for key, columns in columns_by_platform.items():
        p = {name: summarise(subset, columns) for name, subset in SUBSETS.items()}
        p["by_source"] = {s: summarise([r for r in rows if r["source"] == s], columns) for s in sources}
        out["platforms"][key] = p
    abs_err = {k: [sum(abs(float(r[c]) - float(r["official_band"])) for c in cols) / len(cols) for r in rows]
               for k, cols in columns_by_platform.items()}
    for a, b in itertools.combinations(columns_by_platform, 2):
        diff = [x - y for x, y in zip(abs_err[a], abs_err[b])]
        boots = sorted(sum(diff[i] for i in d) / len(d) for d in draws)
        out["paired_mae_differences"].append({
            "a": a, "b": b,
            "mae_difference": sum(diff) / len(diff),
            "ci95": [boots[int(0.025 * BOOTSTRAP_ITERATIONS) - 1], boots[int(0.975 * BOOTSTRAP_ITERATIONS) - 1]],
            "a_closer": sum(d < 0 for d in diff), "tie": sum(d == 0 for d in diff), "b_closer": sum(d > 0 for d in diff),
        })
    return out


august = snapshot(AUGUST)
december = snapshot(DECEMBER)
metrics = {"n": len(rows), **august}  # top-level platforms and pairs = August 2026 (version 1 layout)
metrics["bootstrap"] = {"iterations": BOOTSTRAP_ITERATIONS, "seed": BOOTSTRAP_SEED, "method": "paired percentile"}
metrics["december_2026"] = {
    "columns": DECEMBER,
    "note": ("IELTS Writing Practice and IELTSWritingChecker.org figures are the mean of three runs each; in the paired "
             "comparisons their error on a response is the mean of the three absolute errors. ChatGPT uses "
             "chatgpt_2026_12. Engnovate and Writing9 keep their August scores."),
    **december,
}

(ROOT / "results").mkdir(exist_ok=True)
(ROOT / "results/metrics.json").write_text(json.dumps(metrics, indent=1) + "\n")


def half_up(value, places):
    return Decimal(str(value)).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)


def count(c):
    return str(int(c)) if float(c).is_integer() else f"{half_up(c, 2)}"


def pct(c, n):
    return f"{half_up(Decimal(str(c)) * 100 / Decimal(n), 1)}% ({count(c)}/{n})"


def section(snap, heading_level):
    h = "#" * heading_level
    lines = []
    for name, title in (("all", "All 97 responses"), ("task_1", "Task 1"), ("task_2", "Task 2"),
                        ("academic", "Academic"), ("general_training", "General Training"),
                        ("recent_cambridge_20_21", "Cambridge IELTS 20 and 21 only")):
        n = len(SUBSETS[name])
        lines += [f"{h} {title} (n = {n})", "",
                  "| Platform | MAE | Signed bias | Exact | Within 0.5 | Within 1.0 | More than 1.0 off |",
                  "|---|---|---|---|---|---|---|"]
        for key, label in PLATFORMS.items():
            m = snap["platforms"][key][name]
            lines.append(f"| {label} | {half_up(m['mae'], 2)} | {half_up(m['bias'], 2):+} | {count(m['exact'])} | "
                         f"{pct(m['within_0_5'], n)} | {pct(m['within_1_0'], n)} | {count(m['more_than_1_0'])} |")
        lines.append("")
    lines += [f"{h} Paired MAE differences (all 97 responses)", "",
              f"Difference = MAE of the first platform minus MAE of the second. 95% interval from a paired bootstrap "
              f"({BOOTSTRAP_ITERATIONS:,} resamples, seed {BOOTSTRAP_SEED}). An interval that includes 0 means this "
              "sample cannot separate the two platforms.", "",
              "| First | Second | Difference | 95% interval | First closer | Tie | Second closer |",
              "|---|---|---|---|---|---|---|"]
    for d in snap["paired_mae_differences"]:
        lines.append(f"| {PLATFORMS[d['a']]} | {PLATFORMS[d['b']]} | {d['mae_difference']:+.3f} | "
                     f"{d['ci95'][0]:+.3f} to {d['ci95'][1]:+.3f} | {d['a_closer']} | {d['tie']} | {d['b_closer']} |")
    lines.append("")
    return lines


lines = ["# Results", "", "Generated by `scripts/compute_metrics.py` from `data/scores.csv`. Do not edit by hand.", "",
         "## December 2026", "",
         "IELTS Writing Practice and IELTSWritingChecker.org: mean of three runs each, so counts can be fractions. In the "
         "paired comparisons their error on a response is the mean of the three absolute errors. ChatGPT: December 2026 "
         "score. Engnovate and Writing9: August 2026 scores.", ""]
lines += section(december, 3)
lines += ["## August 2026", "", "Every platform's score as collected by 30 August 2026.", ""]
lines += section(august, 3)
(ROOT / "results/metrics.md").write_text("\n".join(lines).rstrip("\n") + "\n")
print(f"wrote {ROOT / 'results/metrics.json'} and results/metrics.md")
