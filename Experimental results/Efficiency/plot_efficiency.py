#!/usr/bin/env python3
"""Plot reported simulated and measured power-stage efficiency at RL = 22 ohms."""

import argparse
import csv
import math
from pathlib import Path

import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent


def read_efficiency(path):
    """Read and validate the reported stage-efficiency series, sorted by Vin."""
    points = {}
    with path.open(newline="", encoding="utf-8-sig") as stream:
        for row in csv.DictReader(stream):
            vin = float(row["input_voltage_V"])
            efficiency = float(row["power_stage_efficiency_pct"])
            load = float(row["load_resistance_ohm"])
            if not (math.isfinite(vin) and vin > 0 and 0 <= efficiency <= 100):
                raise ValueError(f"Invalid voltage or efficiency in {path.name}: {row}")
            if not math.isclose(load, 22.0):
                raise ValueError(f"Expected a 22-ohm load in {path.name}, got {load}")
            if vin in points:
                raise ValueError(f"Duplicate input voltage in {path.name}: {vin}")
            points[vin] = efficiency
    if not points:
        raise ValueError(f"No measurements found in {path}")
    return sorted(points.items())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--experimental", type=Path, default=HERE / "experimental_efficiency.csv")
    parser.add_argument("--simulated", type=Path, default=HERE / "simulated_efficiency.csv")
    parser.add_argument("--output", type=Path, default=HERE / "efficiency_comparison.png")
    parser.add_argument("--show", action="store_true", help="Display the plot after saving it")
    args = parser.parse_args()

    measured = read_efficiency(args.experimental)
    simulated = read_efficiency(args.simulated)
    if [v for v, _ in measured] != [v for v, _ in simulated]:
        raise ValueError("Experimental and simulation input-voltage points must match.")

    fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")
    for points, label, marker, linestyle in [
        (simulated, "LTspice simulation", "o", "--"),
        (measured, "Practical measurement", "s", "-"),
    ]:
        x, y = zip(*points)
        ax.plot(x, y, marker=marker, linestyle=linestyle, linewidth=2,
                markersize=6, label=label)
    ax.set(title="PMOS buck converter — power-stage efficiency",
           xlabel="Main input voltage (V)", ylabel="Power-stage efficiency (%)")
    ax.set_xticks([v for v, _ in measured])
    ax.set_ylim(0, 100)
    ax.grid(True, alpha=0.25)
    ax.legend(loc="upper right")
    ax.text(0.02, 0.04, "22 Ω load · 100 kHz nominal · auxiliary supply excluded",
            transform=ax.transAxes, fontsize=9)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output, dpi=300, bbox_inches="tight")
    print(f"Saved {args.output.resolve()}")
    if args.show:
        plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
