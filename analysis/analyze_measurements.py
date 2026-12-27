"""Reproduce the lever-arm figures from the five exported CSV files."""
import csv
from pathlib import Path
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
TARGET = 188.0
LABELS = {"p": "P", "pi": "PI", "pid": "PID",
          "pi_disturbed": "PI alone", "pi_feedforward": "PI + feedforward"}
COLORS = ["#B85821", "#00776B", "#495DB0"]
INK = "#162E46"


def read_run(key):
    samples = {}
    with (ROOT / "data" / (key + ".csv")).open(encoding="utf-8-sig", newline="") as src:
        for row in csv.DictReader(src):
            samples.setdefault(float(row["sample"]),
                               (float(row["time_s"]), float(row["position_deg"])))
    t, y = zip(*samples.values())
    errors = [abs(TARGET - angle) for time, angle in zip(t, y) if 1 <= time <= 10]
    return t, y, (len(errors), mean(errors), max(errors))


def plot(runs, keys, title, filename, note):
    fig, axes = plt.subplots(len(keys), 1, figsize=(10, 2.15 * len(keys) + 1.5),
                             sharex=True, sharey=True)
    fig.subplots_adjust(left=.085, right=.97, top=1-1.42/fig.get_figheight(),
                        bottom=.65/fig.get_figheight(), hspace=.55)
    fig.text(.085, 1-.39/fig.get_figheight(), title, weight="bold", fontsize=18, color=INK)
    fig.text(.085, 1-.73/fig.get_figheight(), note, fontsize=11, color="#40596D")
    for ax, key, color in zip(axes, keys, COLORS):
        t, y, (_, mae, _) = runs[key]
        ax.axvspan(0, 1, color="#EEF2F6")
        ax.axhline(TARGET, color=INK, ls="--", lw=1)
        ax.plot(t, y, color=color, lw=1.25)
        ax.set_title(LABELS[key], loc="left", color=color, weight="bold")
        ax.set_title(f"MAE  {mae:.2f}°", loc="right", color=INK, fontsize=11)
        ax.set_ylabel("Angle (°)", color=INK)
        ax.set_xticks(range(11))
        ax.set_xlim(0, 10)
        ax.grid(axis="y", color="#DAE3EA", lw=.65)
        ax.tick_params(length=0, pad=6, colors="#40596D")
        for spine in ax.spines.values():
            spine.set_visible(False)
    axes[-1].set_xlabel("Time (s)", color=INK)
    fig.savefig(OUT / filename, dpi=170, facecolor="white")
    plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)
    runs = {key: read_run(key) for key in LABELS}
    with (OUT / "metrics.csv").open("w", newline="", encoding="utf-8") as dest:
        writer = csv.writer(dest)
        writer.writerow(["run", "samples_1_to_10_s", "mae_deg", "max_abs_error_deg"])
        for key, (_, _, (n, mae, peak)) in runs.items():
            writer.writerow([key, n, f"{mae:.8f}", f"{peak:.8f}"])
            print(f"{key:18} MAE = {mae:.5f} deg  ({n} samples)")
    reduction = 100 * (1 - runs["pi_feedforward"][2][1] / runs["pi_disturbed"][2][1])
    print(f"MAE reduction: {reduction:.2f}%")
    note = "Dashed line = 188° target.   Shaded first second excluded from mean absolute error (MAE)."
    plot(runs, ["p", "pi", "pid"], "Position tracking without injected disturbance",
         "controller-comparison.png", note)
    plot(runs, ["pi_disturbed", "pi_feedforward"],
         "Position tracking under sinusoidal disturbance", "disturbance-comparison.png", note)


if __name__ == "__main__":
    main()
